"""Real SQLite/disks; controlled replica metadata double (not native S3)."""
import os
import time
import unittest
from pathlib import Path
from app.archive_tiers import ArchiveError
from app.crypto import sha,canonical
from app.history import History,drain,scrub
from app.history_keys import (append_key,advance_sqlite,read_key,Schedule,encrypt_history,
                              decrypt_history,generation,metadata)
from app.custody import ReplicaStore,Unavailable
from app.custody_backup import create_bundle,restore_bundle
from app.backup import ledger_export
from app.resilience import report,parse,compare
from app.service import Rechazo
from app.siem_model import scenario
from tests import test_history as fixture
from tests.test_custody import FaultDisk

class ObservedDisk(FaultDisk):
    def __init__(self,path):
        super().__init__(path);self.until=int(time.time())+86400;self.version="v1"
    def observe(self,t,b,version_id=None):
        blob=self.get(t,b)
        return blob,{"version_id":self.version,"retain_until":self.until,"sha256":sha(blob),"bytes":len(blob)}

class LifecycleTest(unittest.TestCase):
    setUpClass=classmethod(fixture.HistoryTest.setUpClass.__func__)
    tearDownClass=classmethod(fixture.HistoryTest.tearDownClass.__func__)
    login=fixture.HistoryTest.login
    tick=fixture.HistoryTest.tick
    fill=fixture.HistoryTest.fill
    aged=fixture.HistoryTest.aged
    def setUp(self):
        fixture.HistoryTest.setUp(self)
        self.store,self.key=self.storage
    def rotate(self,expected=0,resume=False):
        k=self.s.keys
        return advance_sqlite(self.db,self.root,k["audit"],[*k["data"].values(),k["backup"],k["ledger"],k["limiter"]],expected,resume)
    def more(self,seq=2):
        self.siem.ingest(self.asset["agent_token"],scenario(seq,self.now[0],"normal"));self.tick()
        self.now[0]+=901;self.tick()
        self.tok=self.login("lab-a-manager")
    def test_legacy_then_two_generations_and_backup(self):
        self.aged();drain(self.s,self.t,self.store,self.key)
        old=next(self.store.path.glob("*.enc"));original=old.read_bytes()
        k1=self.rotate();self.more();drain(self.s,self.t,self.store,k1)
        k2=self.rotate(1);self.more(3);drain(self.s,self.t,self.store,k2)
        self.assertEqual(sorted(generation(p.read_bytes()) for p in self.store.path.glob("*.enc")),[0,1,2])
        self.assertEqual(old.read_bytes(),original)
        self.assertEqual(len(History(self.s,self.store,k2).search(self.tok)["events"]),9)
        self.assertEqual(scrub(self.s,self.t,self.store,k2)["verified_archived"],9)
        self.assertFalse(History(self.s,self.store,k1).status(self.tok)["available"])
        bundle=self.root/"bundle";b=create_bundle(self.db,self.s.keys,k2,self.store,bundle)
        ledger=ledger_export(self.db,self.s.keys)
        with self.assertRaises(ArchiveError):restore_bundle(bundle,self.root/"bad",b["anchor"],ledger,self.s.keys,k1)
        r=restore_bundle(bundle,self.root/"restored",b["anchor"],ledger,self.s.keys,k2)
        self.assertEqual(r["counts"]["lab-a"]["verified_archived"],9);self.assertEqual(r["state"],"RESTORE_PENDING")
        self.assertFalse(list((self.root/"restored").glob("history.keys.*")))
    def test_pending_publish_before_rotation_can_replay(self):
        self.aged()
        def fail(phase):
            if phase=="published":raise OSError("interrupted")
        with self.assertRaises(OSError):drain(self.s,self.t,self.store,self.key,fail)
        p=next(self.store.path.glob("*.enc"));original=p.read_bytes()
        k=self.rotate()
        self.assertEqual(drain(self.s,self.t,self.store,k)["rows"],3)
        self.assertEqual(p.read_bytes(),original)
    def test_stale_worker_cannot_confirm_after_switch(self):
        self.aged();rot=[]
        def switch(phase):
            if phase=="published":rot.append(self.rotate())
        with self.assertRaises(ArchiveError):drain(self.s,self.t,self.store,self.key,switch)
        self.assertEqual(History(self.s,self.store,rot[0]).status(self.tok)["pending"],3)
        self.assertEqual(drain(self.s,self.t,self.store,rot[0])["rows"],3)
    def test_staged_generation_fail_closed_and_resume(self):
        self.aged();new=append_key(self.root,self.key)
        self.assertFalse(History(self.s,self.store,new).status(self.tok)["available"])
        with self.assertRaises(ArchiveError):drain(self.s,self.t,self.store,new)
        resumed=self.rotate(resume=True);self.assertEqual(resumed,new)
        self.assertTrue(History(self.s,self.store,new).status(self.tok)["available"])
        with self.assertRaises(ArchiveError):self.rotate(resume=True)
    def test_missing_key_file_and_rollback_hold(self):
        self.aged();k=self.rotate();drain(self.s,self.t,self.store,k)
        (self.root/"history.keys.01.json").unlink()
        self.assertEqual(read_key(self.root),self.key)
        self.assertFalse(History(self.s,self.store,self.key).status(self.tok)["available"])
        with self.assertRaises(Rechazo):History(self.s,self.store,self.key).search(self.tok)
        with self.assertRaises(ArchiveError):self.rotate()
    def test_modified_key_file_rejected_by_db_anchor(self):
        self.aged();k=self.rotate();p=self.root/"history.keys.01.json"
        import json
        raw=json.loads(p.read_text());raw["key"]="a"*64;p.write_bytes(canonical(raw))
        wrong=read_key(self.root);self.assertNotEqual(metadata(k),metadata(wrong))
        self.assertFalse(History(self.s,self.store,wrong).status(self.tok)["available"])
    def test_authenticated_generation_and_context(self):
        k=self.rotate();b=encrypt_history(k,"purpose",b"data")
        self.assertEqual(decrypt_history(k,"purpose",b),b"data")
        with self.assertRaises(Exception):decrypt_history(k,"other",b)
        with self.assertRaises(ArchiveError):decrypt_history(self.key,"purpose",b)
        with self.assertRaises(Exception):decrypt_history(k,"purpose",b[:7]+b"\x00\x00\x00\x00"+b[11:])
        self.assertNotIn(self.key,repr(k))
    def test_wrong_expected_generation(self):
        with self.assertRaises(ArchiveError):self.rotate(1)
        self.assertFalse(list(self.root.glob("history.keys.*")))
    def test_roles_and_receipt_drift(self):
        from app.custody_binding import bind_sqlite
        from app.api import create_app
        from fastapi.testclient import TestClient
        from tests.test_mfa import ORIGIN,H
        a=ObservedDisk(self.root/"a");b=ObservedDisk(self.root/"b")
        rep=ReplicaStore("a"*32,a,b,True);bind_sqlite(self.db,rep.binding)
        self.h=History(self.s,rep,self.key)
        self.aged();drain(self.s,self.t,rep,self.key)
        raw,anchor=report(self.s,self.t,rep,self.key);prior=parse(raw,anchor,self.s.keys["audit"])
        self.assertEqual(prior["scanned"],1)
        self.assertEqual(self.h.resilience(self.tok)["replicas"]["a"]["ok"],1)
        with self.assertRaises(ArchiveError):parse(raw,"0"*64,self.s.keys["audit"])
        b.version="v2";raw2,anchor2=report(self.s,self.t,rep,self.key)
        with self.assertRaises(ArchiveError):compare(prior,parse(raw2,anchor2,self.s.keys["audit"]))
        b.version="v1";b.until+=3600
        raw2,anchor2=report(self.s,self.t,rep,self.key)
        self.assertEqual(compare(prior,parse(raw2,anchor2,self.s.keys["audit"]))["new_batches"],0)
        b.until=int(time.time())+120
        self.assertEqual(self.h.resilience(self.tok)["state"],"EXPIRING")
        a.off=True
        self.assertEqual(self.h.resilience(self.tok)["state"],"DEGRADED")
        b.off=True
        self.assertEqual(self.h.resilience(self.tok)["state"],"HOLD")
        with self.assertRaises(ArchiveError):report(self.s,self.t,rep,self.key)
        a.off=b.off=False
        # API authorization is the same manager-only role as historical evidence.
        with TestClient(create_app(self.s,history_storage=(rep,self.key)),base_url=ORIGIN,headers=H) as client:
            name="lab-a-reader"
            self.assertEqual(client.post("/ui/api/login",json={"login":name,"password":self.creds[name]["password"]}).status_code,200)
            self.assertEqual(client.get("/ui/api/siem/history/resilience").status_code,403)
            name="lab-a-manager"
            self.assertEqual(client.post("/ui/api/login",json={"login":name,"password":self.creds[name]["password"]}).status_code,200)
            r=client.get("/ui/api/siem/history/resilience");self.assertEqual(r.status_code,200);self.assertNotIn("records",r.json())
            # Direct manager path exposes only aggregate, never object receipt IDs.
            self.assertNotIn("records",self.h.resilience(self.tok))
