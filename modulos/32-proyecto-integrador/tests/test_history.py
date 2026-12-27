"""Regresión de historia continua con SQLite y disco real, sin mocks de persistencia."""
import json
import multiprocessing
import os
import sqlite3
import tempfile
import unittest
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from fastapi.testclient import TestClient
from app.api import create_app
from app.archive_acceptance import exact
from app.archive_tiers import ArchiveError
from app.assets import Assets
from app.crypto import new_keyring
from app.db import Database,init_sqlite
from app.history import History,drain,scrub
from app.history_schema import install_sqlite,OUTBOX_CAP,HISTORY_CAP
from app.history_store import prepare_storage,load_storage
from app.service import Service,seed,Rechazo
from app.siem import Siem,tick_tenant
from app.siem_model import scenario
from app.config import Policy

class HistoryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base=tempfile.TemporaryDirectory();cls.path=Path(cls.base.name)/"base.db"
        init_sqlite(cls.path);cls.creds={r["login"]:r for r in seed(Database(sqlite_path=cls.path))}
    @classmethod
    def tearDownClass(cls):cls.base.cleanup()
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name)
        self.path=self.root/"lab.db"
        with sqlite3.connect(self.path) as dst,sqlite3.connect(self.__class__.path) as src:src.backup(dst)
        self.db=Database(sqlite_path=self.path);self.now=[1800000000]
        self.s=Service(self.db,new_keyring(),clock=lambda:self.now[0],policy=Policy(session_seconds=1800))
        self.storage=prepare_storage(self.root);install_sqlite(self.db)
        self.h=History(self.s,*self.storage);self.siem=Siem(self.s)
        self.tokens={t:self.login(t+"-manager") for t in ("lab-a","lab-b")}
        self.asset=Assets(self.s).create(self.tokens["lab-a"],"history-fixture")
        self.t="lab-a";self.tok=self.tokens[self.t]
    def login(self,name):return self.s.login(name,self.creds[name]["password"])["access_token"]
    def tick(self,t=None):
        t=t or self.t
        with self.db.tx(True) as c:c.tenant(t,True);return tick_tenant(self.s,c,t)
    def fill(self):
        self.siem.ingest(self.asset["agent_token"],scenario(1,self.now[0],"normal"))
        self.tick();return exact(self.s,self.t)
    def aged(self):
        before=self.fill();self.h.configure(self.tok,0,900,128);self.now[0]+=901
        self.assertEqual(self.tick()["pruned"],len(before));return before
    def drain(self,hook=lambda _:None):return drain(self.s,self.t,*self.storage,hook=hook)
    def test_exact_pending_committed_and_cursor(self):
        old=self.aged();self.assertEqual(exact(self.s,self.t),[])
        p=self.h.status(self.tok);self.assertEqual((p["pending"],p["indexed"],p["reconciled"]),(len(old),0,True))
        first=self.h.search(self.tok,limit=1);self.assertEqual(first["events"][0]["tier"],"pending")
        self.assertEqual(self.drain()["rows"],len(old))
        h=self.h.search(self.tok);self.assertEqual([r["tier"] for r in h["events"]],["archived"]*len(old))
        self.assertEqual([{k:v for k,v in r.items() if k not in ("tier","integrity")} for r in reversed(h["events"])],
                         [{k:v for k,v in r.items() if k not in ("tag","tenant")} for r in old])
        self.assertEqual(len(self.h.search(self.tok,before=first["next_before"])["events"]),len(old)-1)
        self.assertEqual(scrub(self.s,self.t,*self.storage)["verified_archived"],len(old))
        self.assertEqual(self.drain()["rows"],0)
    def test_real_process_exit_after_publish(self):
        old=self.aged()
        def crash():
            self.drain(lambda phase: os._exit(71) if phase=="published" else None)
        child=multiprocessing.get_context("fork").Process(target=crash);child.start();child.join(15)
        if child.is_alive():child.kill();child.join();self.fail("child did not terminate")
        self.assertEqual(child.exitcode,71)
        objects=list((self.root/"history").glob("*.enc"));self.assertEqual(len(objects),1)
        blob=objects[0].read_bytes();self.assertEqual(self.h.status(self.tok)["pending"],len(old))
        self.storage=load_storage(self.root);self.assertEqual(self.drain()["rows"],len(old))
        self.assertEqual(objects[0].read_bytes(),blob);self.assertEqual(len(list((self.root/"history").glob("*.enc"))),1)
    def test_concurrent_claim_and_replay(self):
        old=self.aged()
        import threading
        barrier=threading.Barrier(2)
        def run():return self.drain(lambda phase: barrier.wait(8) if phase=="claimed" else None)
        with ThreadPoolExecutor(2) as ex:results=list(ex.map(lambda _:run(),range(2)))
        self.assertEqual(sorted(x["replay"] for x in results),[False,True])
        self.assertEqual(scrub(self.s,self.t,*self.storage)["indexed"],len(old))
        self.assertEqual(len(list((self.root/"history").glob("*.enc"))),1)
    def test_tampered_ciphertext_fails_closed(self):
        self.aged();self.drain();p=next((self.root/"history").glob("*.enc"));raw=p.read_bytes()
        p.write_bytes(raw[:-1]+bytes([raw[-1]^1]))
        with self.assertRaises(Rechazo) as e:self.h.search(self.tok)
        self.assertEqual(e.exception.code,"history_integrity")
        with self.assertRaises(ArchiveError):scrub(self.s,self.t,*self.storage)
    def test_failed_publish_preserves_pending(self):
        old=self.aged()
        class Broken:
            def put_once(self,*args):raise OSError("synthetic disk full")
        with self.assertRaises(OSError):drain(self.s,self.t,Broken(),self.storage[1])
        self.assertEqual(self.h.status(self.tok)["pending"],len(old));self.assertEqual(self.drain()["rows"],len(old))
    def test_capacity_hold_rolls_back_delete(self):
        old=self.fill();self.h.configure(self.tok,0,900,128)
        with self.db.tx(True) as c:c.execute("UPDATE history_policy SET captured=? WHERE tenant=?",(HISTORY_CAP,self.t))
        self.now[0]+=901
        with self.assertRaises(sqlite3.IntegrityError):self.tick()
        self.assertEqual(exact(self.s,self.t),old)
        self.assertEqual(self.h.status(self.tok)["pending"],0)
    def test_isolation_revision_and_http(self):
        self.aged();self.drain();self.h.configure(self.tokens["lab-b"],0,900,128)
        self.assertEqual(self.h.search(self.tokens["lab-b"])["events"],[])
        with self.assertRaises(Rechazo) as e:self.h.configure(self.tok,0,900,128)
        self.assertEqual(e.exception.code,"history_revision")
        from tests.test_mfa import ORIGIN,H
        with TestClient(create_app(self.s,history_storage=self.storage),base_url=ORIGIN,headers=H) as client:
            name="lab-a-reader"
            self.assertEqual(client.post("/ui/api/login",json={"login":name,"password":self.creds[name]["password"]}).status_code,200)
            self.assertEqual(client.get("/ui/api/siem/history/events").status_code,403)
            name="lab-a-manager"
            self.assertEqual(client.post("/ui/api/login",json={"login":name,"password":self.creds[name]["password"]}).status_code,200)
            self.assertEqual(client.get("/ui/api/siem/history/events").status_code,200)
            self.assertEqual(client.get("/ui/api/siem/history/events?limit=51").status_code,422)
            self.assertEqual(client.post("/ui/api/siem/history/policy",json={"expected_revision":1,"hot_seconds":900,"hot_limit":128},headers={"origin":"https://invalid.example"}).status_code,403)
    def test_disabled_by_default_and_scope(self):
        self.assertFalse(self.h.status(self.tok)["active"])
        self.assertEqual(self.h.status(self.tok)["policy"],None)
        self.fill()
        with self.db.tx(True) as c:c.execute("UPDATE siem_stream SET mode='local_vm' WHERE tenant=?",(self.t,))
        with self.assertRaises(Rechazo) as e:self.h.configure(self.tok,0,900,128)
        self.assertEqual(e.exception.code,"history_mode")

    def test_db_only_backup_refuses_active_history(self):
        from app.backup import backup
        self.aged();path=self.root/"db-only.enc"
        with self.assertRaisesRegex(ValueError,"history_backup_requires"):
            backup(self.db,self.s.keys,path)
        self.assertFalse(path.exists())

    def test_combined_search_before_tick_and_after_transfer(self):
        old=self.fill();self.h.configure(self.tok,0,900,128);self.now[0]+=901
        self.assertEqual([r["tier"] for r in self.h.search(self.tok)["events"]],["hot"]*len(old))
        self.tick()
        self.assertEqual([r["tier"] for r in self.h.search(self.tok)["events"]],["pending"]*len(old))
        self.drain()
        self.assertEqual([r["tier"] for r in self.h.search(self.tok)["events"]],["archived"]*len(old))
