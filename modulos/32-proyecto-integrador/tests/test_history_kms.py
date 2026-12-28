"""Custodio real separado por proceso y socket Unix. Mismo UID en CI, no HSM."""
import errno
import multiprocessing
import os
import socket
import subprocess
import sys
import time
import unittest
from unittest.mock import patch

from app.archive_tiers import ArchiveError
from app.backup import ledger_export
from app.crypto import canonical, sha, write_private
from app.custody_backup import create_bundle, restore_bundle
from app.history import History, drain, purpose, scrub
from app.history_keys import (Schedule, advance_sqlite, decrypt_history, encrypt_history,
                              generation, material, read_key, read_runtime_key, validate)
from app.history_kms import (Broker, CONFIG, MAX_FRAME, RemoteSchedule, SOCKET, configure,
                             endpoint, exchange, recv_frame, b64, decode)
from app.history_store import load_storage
from app.service import Rechazo
from app.siem_model import scenario
from tests import test_history as fixture


def serve_child(keys, sockets, readers, writers, stop, ready):
    Broker(read_key(keys), frozenset(readers), frozenset(writers)).serve(sockets, stop, ready.set)


class KmsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        try:
            with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM):
                pass
        except OSError as e:
            if e.errno not in (errno.EACCES,errno.EPERM,errno.EAFNOSUPPORT) or os.environ.get("LAB32_REQUIRE_UNIX")=="1":
                raise
            raise unittest.SkipTest("AF_UNIX restricted by executor; CI must execute real process tests")
        fixture.HistoryTest.setUpClass.__func__(cls)
    tearDownClass = classmethod(fixture.HistoryTest.tearDownClass.__func__)
    login = fixture.HistoryTest.login
    tick = fixture.HistoryTest.tick
    fill = fixture.HistoryTest.fill
    aged = fixture.HistoryTest.aged

    def setUp(self):
        fixture.HistoryTest.setUp(self)
        # HistoryTest creates its sandbox copy via sqlite3.connect (umask 022).
        # Real LAB32 init uses 0600; mirror production-fixture permissions.
        os.chmod(self.path,0o600)
        self.keys = self.root / "custodian"
        self.sockets = self.root / "socket"
        self.keys.mkdir(mode=0o700)
        self.sockets.mkdir(mode=0o700)
        self.store = self.storage[0]
        write_private(self.root / "keys.json", canonical(self.s.keys))
        self.ctx = multiprocessing.get_context("spawn")
        self.proc = None
        self.addCleanup(self.stop)

    def stop(self):
        if self.proc is None:
            return
        self.stop_flag.set()
        self.proc.join(6)
        if self.proc.is_alive():
            self.proc.kill()
            self.proc.join()
            self.fail("broker did not stop within deadline")
        exitcode = self.proc.exitcode
        self.proc = None
        self.assertEqual(exitcode, 0)

    def start(self, readers=(), writers=None):
        self.assertIsNone(self.proc)
        self.stop_flag = self.ctx.Event()
        self.ready = self.ctx.Event()
        if writers is None:
            writers = (os.getuid(),)
        self.proc = self.ctx.Process(target=serve_child,
            args=(self.keys, self.sockets, readers, writers, self.stop_flag, self.ready))
        self.proc.start()
        self.assertTrue(self.ready.wait(8), "broker failed to start")
        self.assertTrue((self.sockets / SOCKET).is_socket())

    def rotate_and_transfer(self):
        k = self.s.keys
        schedule = advance_sqlite(self.db, self.root, k["audit"],
               (*k["data"].values(), k["backup"], k["ledger"], k["limiter"]))
        self.assertIsInstance(schedule, Schedule)
        for p in [self.root / "history.key", *self.root.glob("history.keys.*.json")]:
            p.rename(self.keys / p.name)
        return schedule

    def connect(self, readers=(), writers=None):
        self.start(readers, writers)
        remote = configure(self.root, self.sockets, os.getuid())
        self.assertIsInstance(remote, RemoteSchedule)
        return remote

    def add_more(self, seq=2):
        self.siem.ingest(self.asset["agent_token"], scenario(seq, self.now[0], "normal"))
        self.tick()
        self.now[0] += 901
        self.tick()
        self.tok = self.login("lab-a-manager")

    def test_real_process_legacy_and_new_archive_restore(self):
        self.aged()
        drain(self.s, self.t, self.store, self.storage[1])
        old_file = next(self.store.path.glob("*.enc"))
        original = old_file.read_bytes()
        sched = self.rotate_and_transfer()
        remote = self.connect()
        self.assertEqual(remote.anchor, sched.anchor)
        store, loaded = load_storage(self.root)
        self.assertEqual(remote, loaded)
        self.assertFalse((self.root / "history.key").exists())
        self.assertFalse(list(self.root.glob("history.keys.*")))
        self.assertFalse(hasattr(remote, "values"))
        with self.assertRaises(ArchiveError):
            material(remote)
        self.add_more()
        drain(self.s, self.t, store, remote)
        self.assertEqual(old_file.read_bytes(), original)
        self.assertEqual(sorted(generation(p.read_bytes()) for p in store.path.glob("*.enc")), [0, 1])
        h = History(self.s, store, remote)
        self.assertEqual(len(h.search(self.tok)["events"]), 6)
        self.assertEqual(scrub(self.s, self.t, store, remote)["verified_archived"], 6)
        self.assertNotIn(sched.values[0], repr(remote))
        self.assertNotIn(sched.values[1], (self.root / CONFIG).read_text())
        b = create_bundle(self.db, self.s.keys, remote, store, self.root / "bundle")
        ledger = ledger_export(self.db, self.s.keys)
        r = restore_bundle(self.root / "bundle", self.root / "candidate", b["anchor"], ledger, self.s.keys, remote)
        self.assertEqual(r["counts"]["lab-a"]["verified_archived"], 6)
        self.assertEqual(r["state"], "RESTORE_PENDING")
        self.assertFalse((self.root / "candidate" / CONFIG).exists())
        self.assertFalse((self.root / "candidate" / "history.key").exists())

    def test_outage_fail_closed_and_pending_replay(self):
        self.aged()
        self.rotate_and_transfer()
        remote = self.connect()
        h = History(self.s, self.store, remote)
        def stop_after_publish(phase):
            if phase == "published":
                self.stop()
        with self.assertRaises(ArchiveError):
            drain(self.s, self.t, self.store, remote, stop_after_publish)
        self.assertFalse(h.status(self.tok)["available"])
        with self.assertRaises(Rechazo):
            h.search(self.tok)
        with self.assertRaises(ArchiveError):
            load_storage(self.root)
        with self.db.tx() as c:
            self.assertEqual(c.one("SELECT count(*) n FROM history_outbox")["n"], 3)
            self.assertEqual(c.one("SELECT count(*) n FROM history_index")["n"], 0)
        obj = next(self.store.path.glob("*.enc"))
        before = obj.read_bytes()
        self.start()
        proxy = read_runtime_key(self.root)
        self.assertEqual(drain(self.s, self.t, self.store, proxy)["rows"], 3)
        self.assertEqual(obj.read_bytes(), before)
        self.assertEqual(len(h.search(self.tok)["events"]), 3)

    def test_read_role_and_tenant_aad(self):
        self.aged()
        sched = self.rotate_and_transfer()
        p = purpose("lab-a", "1" * 64)
        ciphertext = encrypt_history(sched, p, b"synthetic")
        remote = self.connect((os.getuid(),), ())
        self.assertEqual(decrypt_history(remote, p, ciphertext), b"synthetic")
        for invalid in (purpose("lab-b", "1" * 64), purpose("lab-a", "2" * 64), "not-history"):
            with self.assertRaises(ArchiveError):
                decrypt_history(remote, invalid, ciphertext)
        with self.assertRaises(ArchiveError):
            encrypt_history(remote, p, b"synthetic")
        with self.assertRaises(ArchiveError):
            drain(self.s, self.t, self.store, remote)
        with self.db.tx() as c:
            self.assertEqual(c.one("SELECT count(*) n FROM history_outbox")["n"], 3)

    def test_cli_configure_real_process(self):
        self.rotate_and_transfer()
        self.start()
        r=subprocess.run([sys.executable,"-m","app.history_kms","--authorized-disposable-linux-vm",
                          "configure","--dir",str(self.root),"--socket-dir",str(self.sockets),
                          "--server-uid",str(os.getuid()),"--offline-api-and-workers-stopped"],
                         capture_output=True,text=True,timeout=12)
        self.assertEqual(r.returncode,0,r.stdout)
        self.assertIn("KMS_CONFIGURED_RESTART_REQUIRED",r.stdout)
        self.assertTrue(read_runtime_key(self.root).live())

    def test_key_reuse_detected_without_export(self):
        sched = self.rotate_and_transfer()
        remote = self.connect()
        with self.assertRaises(ArchiveError):
            validate(sched.values[0], remote)
        with self.assertRaises(ArchiveError):
            validate(self.s.keys["audit"], remote, [sched.values[1]])

    def test_stale_wrong_anchor_and_generation(self):
        sched = self.rotate_and_transfer()
        remote = self.connect()
        for g, a in [(2, sched.anchor), (1, "0" * 64), (True, sched.anchor)]:
            with self.assertRaises(ArchiveError):
                exchange(self.sockets, os.getuid(), {"op":"describe", "generation":g, "anchor":a})
        write_private(self.root / "history.key", sched.values[0].encode())
        with self.assertRaises(ArchiveError):
            read_runtime_key(self.root)
        (self.root / "history.key").unlink()
        (self.root / CONFIG).write_bytes(b"null")
        with self.assertRaises(ArchiveError):
            read_runtime_key(self.root)
        self.assertTrue(remote.live())  # broker intact; only config is invalid.

    def test_configuration_refuses_local_keys_and_unrotated(self):
        with self.assertRaises(ArchiveError):
            configure(self.root, self.sockets, os.getuid())
        sched = self.rotate_and_transfer()
        self.start()
        # With legacy material left in instance, no config is written.
        write_private(self.root / "history.key", sched.values[0].encode())
        with self.assertRaises(ArchiveError):
            configure(self.root, self.sockets, os.getuid())
        self.assertFalse((self.root / CONFIG).exists())
        (self.root / "history.key").unlink()
        os.chmod(self.path,0o644)
        with self.assertRaises(ArchiveError):
            configure(self.root, self.sockets, os.getuid())
        os.chmod(self.path,0o600)
        with self.db.tx(True) as c:
            c.execute("DELETE FROM history_crypto")
        with self.assertRaises(ArchiveError):
            configure(self.root, self.sockets, os.getuid())

    def test_uid_acl_and_endpoint_permissions(self):
        sched = self.rotate_and_transfer()
        # A different allowed UID, so our actual peer is denied by kernel-derived identity.
        self.start((), (os.getuid() + 1,))
        with self.assertRaises(ArchiveError):
            configure(self.root, self.sockets, os.getuid())
        with self.assertRaises(ArchiveError):
            exchange(self.sockets, os.getuid()+1, {"op":"describe", "generation":1, "anchor":sched.anchor})
        os.chmod(self.sockets, 0o777)
        with self.assertRaises(ArchiveError):
            endpoint(self.sockets, os.getuid())
        os.chmod(self.sockets, 0o700)

    def test_protocol_frame_and_unrecognized_op(self):
        sched = self.rotate_and_transfer()
        remote = self.connect()
        with self.assertRaises(ArchiveError):
            exchange(self.sockets, os.getuid(), {"op":"export", "generation":1, "anchor":sched.anchor})
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as conn:
            conn.settimeout(3)
            conn.connect(str(self.sockets / SOCKET))
            conn.sendall((MAX_FRAME + 1).to_bytes(4,"big"))
            reply = recv_frame(conn, time.monotonic()+3)
            self.assertEqual(reply, {"ok":False,"result":None})
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as conn:
            conn.connect(str(self.sockets / SOCKET))
            raw=b'{"op":"describe","op":"export"}'
            conn.sendall(len(raw).to_bytes(4,"big")+raw)
            reply=recv_frame(conn,time.monotonic()+3)
            self.assertEqual(reply, {"ok":False,"result":None})
        self.assertTrue(remote.live())

    def test_broker_wont_overwrite_existing_socket_path(self):
        sched = self.rotate_and_transfer()
        path = self.sockets / SOCKET
        path.write_text("sentinel")
        with self.assertRaises(ArchiveError):
            Broker(sched, frozenset(), frozenset({os.getuid()})).serve(self.sockets, self.ctx.Event())
        self.assertEqual(path.read_text(), "sentinel")


class KmsCoreTest(unittest.TestCase):
    """Criptografía y matriz ACL sin socket; no sustituye las pruebas nativas."""
    def setUp(self):
        import secrets
        self.schedule = Schedule((secrets.token_hex(32), secrets.token_hex(32)))
        self.server = Broker(self.schedule, frozenset({1020}), frozenset({1021}))
        self.pin = {"generation":1, "anchor":self.schedule.anchor}
        self.purpose = purpose("lab-a", "1"*64)
        self.config = {"version":1,"socket_dir":"/fixture-socket","server_uid":1022,**self.pin}

    def rpc(self, operation, uid=1021, **args):
        return self.server.process(uid, {"op":operation, **self.pin, **args})

    def test_software_key_service_encrypt_old_and_new(self):
        old = encrypt_history(self.schedule.values[0], self.purpose, b"legacy")
        plain = b"fixture"
        current = decode(self.rpc("encrypt",purpose=self.purpose,data=b64(plain)))
        self.assertEqual(generation(old),0)
        self.assertEqual(generation(current),1)
        self.assertEqual(decode(self.rpc("decrypt",uid=1020,purpose=self.purpose,data=b64(old))),b"legacy")
        self.assertEqual(decode(self.rpc("decrypt",uid=1021,purpose=self.purpose,data=b64(current))),plain)
        self.assertEqual(decrypt_history(self.schedule,self.purpose,current),plain)

    def test_scope_role_generation_and_export_denied(self):
        ciphertext = decode(self.rpc("encrypt",purpose=self.purpose,data=b64(b"fixture")))
        for op, uid, args in [
            ("describe",9999,{}), ("export",1021,{}),
            ("encrypt",1020,{"purpose":self.purpose,"data":b64(b"fixture")}),
            ("decrypt",1021,{"purpose":"other","data":b64(ciphertext)}),
            ("encrypt",1021,{"purpose":self.purpose,"data":"invalid!"}),
        ]:
            with self.assertRaises(ArchiveError):self.rpc(op,uid,**args)
        with self.assertRaises(Exception):
            self.rpc("decrypt",purpose=purpose("lab-b","1"*64),data=b64(ciphertext))
        for pin in [{"generation":2,"anchor":self.schedule.anchor},{"generation":1,"anchor":"0"*64},
                    {"generation":True,"anchor":self.schedule.anchor}]:
            with self.assertRaises(ArchiveError):
                self.server.process(1021,{"op":"describe",**pin})

    def test_proxy_contract_and_fingerprint_commitment(self):
        def fixture_rpc(path,uid,value):
            self.assertEqual(uid,1022)
            return self.server.process(1021,value)
        with patch("app.history_kms.exchange", side_effect=fixture_rpc):
            remote=RemoteSchedule.from_config(self.config)
            self.assertTrue(remote.live())
            self.assertFalse(hasattr(remote,"values"))
            for key in self.schedule.values:
                self.assertNotIn(key,repr(remote))
                with self.assertRaises(ArchiveError):validate(key,remote)
            blob=encrypt_history(remote,self.purpose,b"test")
            self.assertEqual(decrypt_history(remote,self.purpose,blob),b"test")
        false={"generation":1,"anchor":self.schedule.anchor,"fingerprints":["a"*64,"b"*64]}
        with patch("app.history_kms.exchange", return_value=false):
            with self.assertRaises(ArchiveError):RemoteSchedule.from_config(self.config)

    def test_config_rejects_unknown_and_bad_pins(self):
        for change in ({"version":True},{"generation":0},{"server_uid":0},{"anchor":"wrong"},{"extra":1}):
            with self.assertRaises(ArchiveError):RemoteSchedule.from_config({**self.config,**change})


if __name__ == "__main__":
    unittest.main()
