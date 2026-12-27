"""Contract tests: two real local directories + injected transport failure; not S3/WORM."""
import os
import sqlite3
import tempfile
import unittest
from pathlib import Path
from app.archive_tiers import ArchiveError
from app.custody import ReplicaStore,Unavailable,Absent,identity
from app.custody_binding import bind_sqlite
from app.custody_backup import create_bundle,restore_bundle
from app.backup import ledger_export
from app.db import Database
from app.history import History,drain,scrub
from app.history_store import Store
from app.service import Rechazo
from app.siem_model import scenario
from tests import test_history as fixture

class FaultDisk:
    def __init__(self,path):
        path.mkdir(mode=0o700);self.store=Store(path);self.off=False
    def get(self,t,b):
        if self.off:raise Unavailable("test transport")
        try:return self.store.get(t,b)
        except FileNotFoundError:raise Absent("test missing")
    def put_once(self,t,b,blob):
        if self.off:raise Unavailable("test transport")
        return self.store.put_once(t,b,blob)

class CustodyTest(unittest.TestCase):
    setUpClass=classmethod(fixture.HistoryTest.setUpClass.__func__)
    tearDownClass=classmethod(fixture.HistoryTest.tearDownClass.__func__)
    login=fixture.HistoryTest.login
    tick=fixture.HistoryTest.tick
    fill=fixture.HistoryTest.fill
    aged=fixture.HistoryTest.aged
    def setUp(self):
        fixture.HistoryTest.setUp(self)
        self.a=FaultDisk(self.root/"a");self.b=FaultDisk(self.root/"b")
        self.ns="a"*32;self.rep=ReplicaStore(self.ns,self.a,self.b,True)
        self.local=self.storage[0];self.key=self.storage[1]
        bind_sqlite(self.db,self.rep.binding)
        self.h=History(self.s,self.rep,self.key)
    def transfer(self):return drain(self.s,self.t,self.rep,self.key)
    def batch(self):
        with self.db.tx() as c:return c.one("SELECT batch_id FROM history_batch WHERE tenant=?",(self.t,))["batch_id"]
    def test_no_commit_with_one_copy_then_resume_same_bytes(self):
        old=self.aged();self.b.off=True
        with self.assertRaises(Unavailable):self.transfer()
        batch=self.batch();original=self.a.get(self.t,batch)
        self.assertEqual(self.h.status(self.tok)["pending"],len(old))
        self.assertEqual(self.h.status(self.tok)["indexed"],0)
        self.b.off=False;self.assertEqual(self.transfer()["rows"],len(old))
        self.assertEqual(self.b.get(self.t,batch),original)
        self.assertEqual(self.a.get(self.t,batch),original)
        self.assertEqual(scrub(self.s,self.t,self.rep,self.key)["verified_archived"],len(old))
    def test_degraded_read_but_full_scrub_requires_two(self):
        old=self.aged();self.transfer();self.a.off=True
        self.assertEqual(len(self.h.search(self.tok)["events"]),len(old))
        with self.assertRaises(Unavailable):scrub(self.s,self.t,self.rep,self.key)
        self.b.off=True
        with self.assertRaises(Rechazo) as e:self.h.search(self.tok)
        self.assertEqual(e.exception.code,"history_integrity")
    def test_divergence_not_masked_by_other_copy(self):
        self.aged();self.transfer()
        p=next(self.b.store.path.glob("*.enc"));blob=p.read_bytes();p.write_bytes(blob[:-1]+bytes([blob[-1]^1]))
        with self.assertRaises(Rechazo) as e:self.h.search(self.tok)
        self.assertEqual(e.exception.code,"history_integrity")
        with self.assertRaises(ArchiveError):scrub(self.s,self.t,self.rep,self.key)
    def test_missing_not_transport_fallback(self):
        self.aged();self.transfer();next(self.b.store.path.glob("*.enc")).unlink()
        with self.assertRaises(Rechazo):self.h.search(self.tok)
    def test_binding_blocks_local_downgrade(self):
        self.aged()
        wrong=History(self.s,self.local,self.key)
        self.assertFalse(wrong.status(self.tok)["available"])
        with self.assertRaises(ArchiveError):drain(self.s,self.t,self.local,self.key)
        with self.assertRaises(Rechazo):wrong.search(self.tok)
        with self.assertRaises(ArchiveError):bind_sqlite(self.db,identity("b"*32))
        self.assertEqual(self.h.status(self.tok)["pending"],3)
    def test_no_remote_store_no_activation(self):
        h=History(self.s,self.local,self.key)
        with self.assertRaises(Rechazo):h.configure(self.tok,0,900,128)
        self.assertFalse(h.status(self.tok)["active"])
    def test_bundle_restore_after_both_remote_unavailable(self):
        old=self.aged();self.transfer()
        # One batch pending and one event group still hot in same coordinated snapshot.
        self.siem.ingest(self.asset["agent_token"],scenario(2,self.now[0],"normal"));self.tick()
        self.now[0]+=901;self.tick()
        # Renew fixture token after 1802 logical seconds.
        self.tok=self.login("lab-a-manager");self.siem.ingest(self.asset["agent_token"],scenario(3,self.now[0],"normal"));self.tick()
        store=self.rep
        dest=self.root/"bundle";result=create_bundle(self.db,self.s.keys,self.key,store,dest)
        self.assertEqual((result["hot"],result["counts"]["lab-a"]["verified_archived"],result["counts"]["lab-a"]["verified_pending"]),(3,len(old),3))
        ledger=ledger_export(self.db,self.s.keys);self.a.off=self.b.off=True
        restored=self.root/"restored";out=restore_bundle(dest,restored,result["anchor"],ledger,self.s.keys,self.key)
        self.assertEqual(out["counts"],result["counts"])
        self.assertEqual(out["state"],"RESTORE_PENDING")
        with Database(sqlite_path=restored/"lab.db").tx() as c:
            self.assertEqual(c.one("SELECT status FROM system_state WHERE id=1")[0],"RESTORE_PENDING")
            self.assertEqual(c.one("SELECT count(*) FROM sessions WHERE revoked=0")[0],0)
            self.assertEqual(c.one("SELECT count(*) FROM agent_credentials")[0],0)
            self.assertEqual(c.one("SELECT count(*) FROM history_index")[0],3)
            self.assertEqual(c.one("SELECT count(*) FROM history_outbox")[0],3)
            self.assertEqual(c.one("SELECT count(*) FROM siem_events")[0],3)
        self.assertEqual(len(list((restored/"objects").glob("*.enc"))),1)
        self.assertFalse((restored/"history.key").exists())
    def test_bundle_refuses_missing_replica(self):
        self.aged();self.transfer();self.a.off=True
        with self.assertRaises(Unavailable):create_bundle(self.db,self.s.keys,self.key,self.rep,self.root/"bad")
        self.assertFalse((self.root/"bad/manifest.enc").exists())
    def test_restore_wrong_anchor_and_tampered_object(self):
        self.aged();self.transfer();bundle=self.root/"bundle"
        result=create_bundle(self.db,self.s.keys,self.key,self.rep,bundle)
        ledger=ledger_export(self.db,self.s.keys)
        with self.assertRaises(ArchiveError):restore_bundle(bundle,self.root/"wrong","0"*64,ledger,self.s.keys,self.key)
        self.assertFalse((self.root/"wrong").exists())
        p=next((bundle/"objects").glob("*.enc"));blob=p.read_bytes();p.write_bytes(blob[:-1]+bytes([blob[-1]^1]))
        with self.assertRaises(ArchiveError):restore_bundle(bundle,self.root/"corrupt",result["anchor"],ledger,self.s.keys,self.key)
        self.assertFalse((self.root/"corrupt").exists())
    def test_bundle_key_not_reused(self):
        self.aged();self.transfer()
        with self.assertRaises(ArchiveError):create_bundle(self.db,self.s.keys,self.s.keys["backup"],self.rep,self.root/"bad")
