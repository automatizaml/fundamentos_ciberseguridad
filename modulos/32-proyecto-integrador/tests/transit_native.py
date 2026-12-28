"""Real disposable OpenBao TLS acceptance; explicitly invoked on owned CI runner."""
import os
import re
import secrets
import subprocess
import sys
import tempfile
import time
import unittest
import uuid
from pathlib import Path

from app.archive_tiers import ArchiveError
from app.crypto import canonical, sha, write_private
from app.history import History, drain, scrub
from app.history_keys import advance_sqlite, generation
from app.history_kms import configure, SOCKET
from app.history_store import load_storage
from app.siem_model import scenario
from app.service import Rechazo
from app.tls_lab import generate
from app.history_transit import TransitHTTP, URL, name_for, MANIFEST, PIN, wrap_key
from tests import test_history as fixture

IMAGE = "ghcr.io/openbao/openbao:2.7.4@sha256:6e7c059d654591ae0bc342e9d86d7f8e8c63ecc3353d1b7ea9087da302969908"


class NativeTransit(unittest.TestCase):
    setUpClass = classmethod(fixture.HistoryTest.setUpClass.__func__)
    tearDownClass = classmethod(fixture.HistoryTest.tearDownClass.__func__)
    login = fixture.HistoryTest.login
    tick = fixture.HistoryTest.tick
    fill = fixture.HistoryTest.fill
    aged = fixture.HistoryTest.aged

    def setUp(self):
        self.assertEqual(os.environ.get("LAB32_DISPOSABLE_TRANSIT_FIXTURE"), "1")
        self.assertNotEqual(os.getuid(), 0)
        fixture.HistoryTest.setUp(self)
        os.chmod(self.path, 0o600)
        write_private(self.root/"keys.json", canonical(self.s.keys))
        self.docker = "lab32-transit-" + uuid.uuid4().hex
        self.proc = None
        self.store = self.storage[0]
        self.addCleanup(self.cleanup)
        self.tls = self.root/"tls"
        generate(self.tls)
        write_private(self.tls/"config.hcl", b'''
ui = false
api_addr = "https://127.0.0.1:18200"
storage "inmem" {}
listener "tcp" {
  address = "0.0.0.0:8200"
  tls_cert_file = "/lab/server.pem"
  tls_key_file = "/lab/server-key.pem"
  tls_min_version = "tls12"
}
''')
        self.ca = (self.tls/"ca.pem").read_bytes()
        subprocess.run(["docker","run","-d","--platform","linux/amd64","--name",self.docker,
                        "--user",f"{os.getuid()}:{os.getgid()}",
                        "--cap-drop","ALL","--security-opt","no-new-privileges",
                        "--read-only","--tmpfs","/tmp:rw,nosuid,nodev,mode=1777",
                        "--mount",f"type=bind,source={self.tls},target=/lab,readonly",
                        "--publish","127.0.0.1:18200:8200","--entrypoint","/usr/bin/bao",
                        IMAGE,"server","-config=/lab/config.hcl"], check=True)
        self.bootstrap = TransitHTTP(self.ca, "bootstrap-placeholder")
        self.addCleanup(self.bootstrap.close)
        for _ in range(60):
            try:
                r = self.bootstrap.client.get("/v1/sys/health")
                if r.status_code == 501:
                    break
                self.fail("Expected fresh uninitialized OpenBao")
            except (OSError, __import__("httpx").HTTPError):
                time.sleep(.5)
        else:
            self.fail("OpenBao TLS startup failed")
        initial = self.api(self.bootstrap, "POST", "/v1/sys/init",
                           {"secret_shares":1,"secret_threshold":1}, (200,))
        self.api(self.bootstrap, "POST", "/v1/sys/unseal",
                 {"key":initial["keys_base64"][0]}, (200,))
        self.root_client = TransitHTTP(self.ca, initial["root_token"])
        self.addCleanup(self.root_client.close)
        self.api(self.root_client,"POST","/v1/sys/mounts/transit",{"type":"transit"})
        del initial

    def cleanup(self):
        if self.proc:
            self.proc.terminate()
            try: self.proc.wait(timeout=8)
            except subprocess.TimeoutExpired:
                self.proc.kill()
                self.proc.wait()
        if hasattr(self,"docker"):
            subprocess.run(["docker","rm","-f",self.docker],stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL)

    def api(self, client, method, path, body=None, allowed=(200,204)):
        r = client.client.request(method,path,json=body)
        self.assertIn(r.status_code,allowed,f"{method} {path}: HTTP {r.status_code}")
        return r.json() if r.content and r.status_code in (200,201) else {}

    def token(self, name, policy):
        self.api(self.root_client,"PUT","/v1/sys/policies/acl/"+name,{"policy":policy})
        result = self.api(self.root_client,"POST","/v1/auth/token/create",
                          {"policies":[name],"no_default_policy":True,"ttl":"15m",
                           "explicit_max_ttl":"15m","renewable":False},(200,))
        return result["auth"]["client_token"]

    def add_more(self, seq):
        self.siem.ingest(self.asset["agent_token"], scenario(seq,self.now[0],"normal"))
        self.tick()
        self.now[0] += 901
        self.tick()
        self.tok = self.login("lab-a-manager")

    def test_real_transit_migration_immutability_acl_and_outage(self):
        self.aged()
        drain(self.s,self.t,self.store,self.storage[1])
        k = self.s.keys
        schedule = advance_sqlite(self.db,self.root,k["audit"],
                    (*k["data"].values(),k["backup"],k["ledger"],k["limiter"]))
        self.add_more(2)
        drain(self.s,self.t,self.store,schedule)
        old = {p:p.read_bytes() for p in self.store.path.glob("*.enc")}
        self.assertEqual(sorted(generation(b) for b in old.values()),[0,1])
        names = [name_for(schedule.anchor,i) for i in range(2)]
        def stanza(path, caps):
            return 'path "'+path+'" { capabilities = ['+','.join('"'+c+'"' for c in caps)+'] }\n'
        import_policy = stanza("transit/wrapping_key",["read"])
        runtime_policy = ""
        for i,name in enumerate(names):
            for path,caps in [("keys/"+name,["read"]),("decrypt/"+name,["update"])]:
                import_policy += stanza("transit/"+path,caps)
                runtime_policy += stanza("transit/"+path,caps)
            import_policy += stanza("transit/keys/"+name+"/import",["create","update"])
            import_policy += stanza("transit/encrypt/"+name,["update"])
            if i==1:
                runtime_policy += stanza("transit/encrypt/"+name,["update"])
        # A disposable, unrelated key checks the exact import HTTP contract before
        # importing historic material. It is not in the manifest or runtime ACL.
        probe_name = name_for(schedule.anchor,2)
        import_policy += stanza("transit/keys/"+probe_name+"/import",["create","update"])
        importer = self.token("lab32-importer",import_policy)
        runtime = self.token("lab32-runtime",runtime_policy)
        with __import__("contextlib").closing(TransitHTTP(self.ca,importer)) as probe:
            pem = probe.request("GET","wrapping_key")["public_key"]
            payload = {"ciphertext":wrap_key(pem,secrets.token_bytes(32)),
                       "hash_function":"SHA256","type":"aes256-gcm96","allow_rotation":False,
                       "exportable":False,"allow_plaintext_backup":False,"derived":False}
            result = probe.client.post("/v1/transit/keys/"+probe_name+"/import",json=payload)
            if result.status_code not in (200,204):
                raw = result.json().get("errors",[])
                safe = re.sub(r"[A-Za-z0-9_+/=.:-]{16,}", "[redacted]",str(raw))[:400]
                self.fail(f"Synthetic probe import HTTP {result.status_code}: {safe}")
        for dirname in ("custodian","admin","runtime","socket"):
            (self.root/dirname).mkdir(mode=0o700)
        offline = self.root/"custodian"
        for p in [self.root/"history.key",*self.root.glob("history.keys.*.json")]:
            p.rename(offline/p.name)
        admin = self.root/"admin"
        dest = self.root/"runtime"
        write_private(admin/"ca.pem",self.ca)
        write_private(admin/"admin.token",importer.encode())
        result = subprocess.run([sys.executable,"-m","app.history_transit",
                          "--authorized-disposable-linux-vm","--offline-api-and-workers-stopped",
                          "--keys-dir",str(offline),"--admin-dir",str(admin),"--manifest-dir",str(dest)],
                          capture_output=True,text=True,timeout=90)
        if result.returncode:
            # Synthetic fixture only, no audit log or unfiltered secrets.
            logs = subprocess.run(["docker","logs","--tail","100",self.docker],
                                  capture_output=True,text=True,timeout=10)
            for line in (logs.stdout+"\n"+logs.stderr).splitlines():
                if "[ERROR]" in line or "[WARN]" in line:
                    safe = re.sub(r"[A-Za-z0-9_+/=.:-]{16,}", "[redacted]", line)
                    print("BAO_FIXTURE_DIAGNOSTIC:", safe[:500])
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)
        self.assertIn("TRANSIT_IMPORT_VERIFIED",result.stdout)
        write_private(dest/PIN, canonical({"version":1,"manifest_sha256":sha((dest/MANIFEST).read_bytes())}))
        write_private(dest/"ca.pem",self.ca)
        write_private(dest/"runtime.token",runtime.encode())
        self.api(self.root_client,"POST","/v1/auth/token/revoke",{"token":importer})
        with __import__("contextlib").closing(TransitHTTP(self.ca,importer)) as revoked:
            self.api(revoked,"GET","/v1/transit/keys/"+names[0],allowed=(403,))
        (admin/"admin.token").unlink()
        with __import__("contextlib").closing(TransitHTTP(self.ca,runtime)) as restricted:
            for method,path in [
                    ("GET","export/encryption-key/"+names[0]),
                    ("POST","keys/"+names[0]+"/rotate"),
                    ("POST","keys/"+names[0]+"/import"),
                    ("POST","encrypt/"+names[0]),
                    ("POST","keys/"+names[1]+"/config")]:
                self.api(restricted,method,"/v1/transit/"+path,{},(403,))
        sockets = self.root/"socket"
        self.proc = subprocess.Popen([sys.executable,"-m","app.history_kms",
                     "--authorized-disposable-linux-vm","serve","--transit-dir",str(dest),
                     "--socket-dir",str(sockets),"--writer-uid",str(os.getuid())])
        for _ in range(100):
            if (sockets/SOCKET).is_socket():
                break
            self.assertIsNone(self.proc.poll(),"External broker failed to start")
            time.sleep(.1)
        else:
            self.fail("External broker was not ready")
        remote = configure(self.root,sockets,os.getuid())
        self.assertEqual(remote.anchor,schedule.anchor)
        self.assertEqual(len(History(self.s,self.store,remote).search(self.tok)["events"]),6)
        self.add_more(3)
        drain(self.s,self.t,self.store,remote)
        self.assertEqual(scrub(self.s,self.t,self.store,remote)["verified_archived"],9)
        self.assertEqual(len(History(self.s,self.store,remote).search(self.tok)["events"]),9)
        for path,data in old.items():
            self.assertEqual(path.read_bytes(),data)
        self.assertEqual(sorted(generation(p.read_bytes()) for p in self.store.path.glob("*.enc")),[0,1,1])
        self.assertFalse((self.root/"history.key").exists())
        self.assertFalse(list(self.root.glob("history.keys.*")))
        history_online = History(self.s,self.store,remote)
        self.add_more(4)
        def outage(phase):
            if phase=="published":
                subprocess.run(["docker","stop","-t","1",self.docker],check=True)
        with self.assertRaises(ArchiveError):
            drain(self.s,self.t,self.store,remote,outage)
        self.assertFalse(history_online.status(self.tok)["available"])
        with self.assertRaises(Rechazo):
            history_online.search(self.tok)
        with self.assertRaises(ArchiveError):
            History(self.s,self.store,remote)
        with self.assertRaises(ArchiveError):
            load_storage(self.root)
        with self.db.tx() as c:
            self.assertEqual(c.one("SELECT count(*) n FROM history_outbox")["n"],3)
            self.assertEqual(c.one("SELECT count(*) n FROM history_index")["n"],9)
        for path,data in old.items():
            self.assertEqual(path.read_bytes(),data)
        print("OPENBAO_NATIVE: 2 historical formats, unchanged objects, 9 verified events, ACL denies, outage HOLD")


if __name__ == "__main__":
    unittest.main(verbosity=2)
