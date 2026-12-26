import json,sqlite3,sys,tempfile,unittest,os,io,tarfile,copy
from pathlib import Path
from contextlib import closing
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/"codigo"))
import triage,casos,utc,plazos,aprobacion,dependencias,huella,adquisicion,custodia,imagen,metadata,eventos,timeline,correlacion,linux_fixture,windows_fixture,cloud_fixture,privacidad,hipotesis,rpo,cadena_backup,backup_sqlite,replay,restore_files,tenant_restore,servicio,metricas,comunicacion,acciones,causa,integrador
T="2026-12-26T12:00:00Z"; T1="2026-12-26T12:01:00Z"
B=dict(tenant="a",asset="firma-a",sensor="s",source="app")
E=dict(source="app",event_id="1",timestamp=T,received=T1,kind="access",outcome="denied",request_id="rq")
def norm(e=E,b=B): return eventos.project(e,b)
class Triage(unittest.TestCase):
 def test_p1(self): self.assertEqual(triage.prioritize("critical","credible","gap")["priority"],"P1")
 def test_confirmed(self): self.assertEqual(triage.prioritize("medium","confirmed","known")["status"],"INCIDENT")
 def test_unknown(self): self.assertEqual(triage.prioritize("unknown","unknown","gap")["priority"],"P2")
 def test_invalid(self):
  with self.assertRaises(ValueError): triage.prioritize("invalid","unknown","gap")
class Casos(unittest.TestCase):
 def test_update(self): self.assertEqual(casos.transition({"state":"OPEN","version":0},"TRIAGED",0,"e","r")[0]["version"],1)
 def test_stale(self): self.assertEqual(casos.transition({"state":"OPEN","version":1},"TRIAGED",0,"e","r")[1],"STALE")
 def test_skip(self): self.assertEqual(casos.transition({"state":"OPEN","version":0},"CLOSED",0,"e","r")[1],"INVALID")
 def test_evidence(self): self.assertEqual(casos.transition({"state":"OPEN","version":0},"TRIAGED",0,"","r")[1],"REVIEW_REQUIRED")
 def test_reopen(self): self.assertEqual(casos.transition({"state":"CLOSED","version":4},"INVESTIGATING",4,"e","r")[1],"UPDATED")
class Utc(unittest.TestCase):
 def test_offset(self): self.assertEqual(utc.parse("2026-12-26T09:00:00-03:00"),utc.parse(T))
 def test_naive(self):
  with self.assertRaises(ValueError): utc.parse("2026-12-26T12:00:00")
 def test_overlap(self): self.assertEqual(utc.order(utc.interval(T,0,60),utc.interval(T1,0,1)),"OVERLAP")
 def test_order(self): self.assertEqual(utc.order(utc.interval(T,0,1),utc.interval(T1,0,1)),"A_BEFORE_B")
 def test_uncertainty(self):
  with self.assertRaises(ValueError): utc.interval(T,0,-1)
class Plazos(unittest.TestCase):
 def test_due(self): self.assertEqual(plazos.schedule(T,T1,{"ack":1})["ack"]["state"],"DUE_REVIEW")
 def test_pending(self): self.assertEqual(plazos.schedule(T,T1,{"ack":2})["ack"]["state"],"PENDING")
 def test_reversed(self):
  with self.assertRaises(ValueError): plazos.schedule(T1,T,{"ack":1})
 def test_negative(self):
  with self.assertRaises(ValueError): plazos.schedule(T,T1,{"ack":-1})
class Aprobacion(unittest.TestCase):
 def call(self,**kw):
  a=dict(case="c",tenant="a",target="s",requester="r",approver="p",expires=T1,now=T,scope={"tenant":"a","assets":["s"]},rollback=True,dependencies=True);a.update(kw);return aprobacion.propose(**a)
 def test_candidate(self): self.assertEqual(self.call(),"PROPOSAL_ONLY")
 def test_self(self): self.assertEqual(self.call(approver="r"),"NO_APPROVAL")
 def test_expired(self): self.assertEqual(self.call(now=T1),"EXPIRED")
 def test_scope(self): self.assertEqual(self.call(tenant="b"),"OUT_OF_SCOPE")
 def test_rollback(self): self.assertEqual(self.call(rollback=False),"HOLD")
class Dependencias(unittest.TestCase):
 def test_phases(self): self.assertEqual(dependencias.phases({"db":[],"api":["db"],"proxy":["api"]}),[["db"],["api"],["proxy"]])
 def test_affected(self): self.assertEqual(dependencias.affected({"db":[],"api":["db"],"proxy":["api"]},"db"),["api","proxy"])
 def test_cycle(self):
  with self.assertRaises(ValueError): dependencias.phases({"a":["b"],"b":["a"]})
 def test_missing(self):
  with self.assertRaises(ValueError): dependencias.phases({"a":["b"]})
class Huella(unittest.TestCase):
 def test_sha(self): self.assertEqual(len(huella.sha(b"a")),64)
 def test_manifest(self): self.assertEqual(huella.verify({"a":b"x"},huella.manifest({"a":b"x"})),{"missing":[],"extra":[],"changed":[]})
 def test_changed(self): self.assertEqual(huella.verify({"a":b"y","c":b"x"},huella.manifest({"a":b"x","b":b"x"})),{"missing":["b"],"extra":["c"],"changed":["a"]})
 def test_hmac(self): self.assertTrue(huella.check({"a":1},b"fixture-only",huella.seal({"a":1},b"fixture-only")))
 def test_hmac_change(self): self.assertFalse(huella.check({"a":2},b"fixture-only",huella.seal({"a":1},b"fixture-only")))
class Adquisicion(unittest.TestCase):
 def setUp(self): self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup);self.root=Path(self.temp.name);(self.root/"source.bin").write_bytes(b"LAB27")
 def test_copy(self): self.assertTrue(adquisicion.copy_fixture(self.root)["equal"])
 def test_exclusive(self):
  adquisicion.copy_fixture(self.root)
  with self.assertRaises(FileExistsError): adquisicion.copy_fixture(self.root)
 def test_size(self):
  with self.assertRaises(ValueError): adquisicion.copy_fixture(self.root,limit=2)
 def test_profile(self):
  with self.assertRaises(ValueError): adquisicion.copy_fixture(self.root,src="other.bin")
 def test_symlink(self):
  (self.root/"source.bin").unlink();(self.root/"own.bin").write_bytes(b"x");(self.root/"source.bin").symlink_to(self.root/"own.bin")
  with self.assertRaises(OSError): adquisicion.copy_fixture(self.root)
class Custodia(unittest.TestCase):
 def setUp(self): self.rows=[dict(event_id="1",artifact="e1",actor="a",action="collect",timestamp=T),dict(event_id="2",artifact="e1",actor="b",action="review",timestamp=T1)]
 def test_ok(self):
  rows,head=custodia.chain(self.rows);self.assertTrue(custodia.validate(rows,head))
 def test_tamper(self):
  rows,head=custodia.chain(self.rows);rows[0]["data"]["actor"]="x";self.assertFalse(custodia.validate(rows,head))
 def test_truncate(self):
  rows,head=custodia.chain(self.rows);self.assertFalse(custodia.validate(rows[:-1],head))
 def test_reorder(self):
  with self.assertRaises(ValueError): custodia.chain(self.rows[::-1])
 def test_duplicate(self):
  with self.assertRaises(ValueError): custodia.chain([self.rows[0],self.rows[0]])
class Imagen(unittest.TestCase):
 def test_roundtrip(self):
  r=imagen.parse(imagen.build([b"abc",b"de"]));self.assertEqual([(x["offset"],x["size"]) for x in r],[(12,3),(17,2)])
 def test_truncate(self):
  with self.assertRaises(ValueError): imagen.parse(imagen.build([b"a"])[:-1])
 def test_trailing(self):
  with self.assertRaises(ValueError): imagen.parse(imagen.build([])+b"x")
 def test_header(self):
  with self.assertRaises(ValueError): imagen.parse(b"bad")
class Metadata(unittest.TestCase):
 def test_size(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"own";p.write_bytes(b"abc");self.assertEqual(metadata.inspect(p)["size"],3)
 def test_directory(self):
  with tempfile.TemporaryDirectory() as d:
   with self.assertRaises(ValueError): metadata.inspect(d)
 def test_symlink(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"own";p.write_bytes(b"x");q=Path(d)/"alias";q.symlink_to(p)
   with self.assertRaises(ValueError): metadata.inspect(q)
class Eventos(unittest.TestCase):
 def test_norm(self): self.assertEqual(norm()["t"],utc.parse(T).isoformat())
 def test_scope(self):
  with self.assertRaises(ValueError): norm(dict(E,tenant="b"))
 def test_source(self):
  with self.assertRaises(ValueError): norm(dict(E,source="proxy"))
 def test_conflict(self): self.assertEqual(norm()["key"],norm(dict(E,outcome="allowed"))["key"]);self.assertNotEqual(norm()["hash"],norm(dict(E,outcome="allowed"))["hash"])
 def test_privacy(self): self.assertNotIn("secret",norm(dict(E,secret="fake")))
class Timeline(unittest.TestCase):
 def test_duplicate(self): self.assertEqual(timeline.merge([norm(),norm()])["duplicate"],1)
 def test_conflict(self): self.assertEqual(len(timeline.merge([norm(),norm(dict(E,outcome="allowed"))])["conflicts"]),1)
 def test_tenants(self): self.assertEqual(len(timeline.merge([norm(),norm(E,dict(B,tenant="b"))])["events"]),2)
 def test_order(self): self.assertEqual(timeline.merge([norm(dict(E,event_id="2",timestamp=T1)),norm()])["events"][0]["t"],utc.parse(T).isoformat())
class Correlacion(unittest.TestCase):
 def setUp(self): self.a=norm();self.b=norm(dict(E,event_id="2",timestamp=T1))
 def test_boundary(self): self.assertEqual(len(correlacion.join([self.a],[self.b],60)),1)
 def test_window(self): self.assertFalse(correlacion.join([self.a],[self.b],59))
 def test_scope(self): self.assertFalse(correlacion.join([self.a],[dict(self.b,tenant="b")],60))
 def test_noid(self): self.assertFalse(correlacion.join([self.a],[dict(self.b,request_id=None)],60))
class Linux(unittest.TestCase):
 def test_valid(self): self.assertEqual(linux_fixture.parse("LAB27 unit=demo.service action=reload result=ok ref=chg-01")["action"],"reload")
 def test_invalid(self): self.assertIsNone(linux_fixture.parse("LAB27 unit=demo.service action=unknown result=ok ref=chg-01"))
 def test_trailing(self): self.assertIsNone(linux_fixture.parse("LAB27 unit=demo.service action=reload result=ok ref=chg-01 extra"))
class Windows(unittest.TestCase):
 def test_xml(self): self.assertEqual(windows_fixture.parse((ROOT/"fixtures/windows-event.xml").read_text())["id"],90027)
 def test_dtd(self):
  with self.assertRaises(ValueError): windows_fixture.parse("<!DOCTYPE a><a/>")
 def test_missing(self):
  with self.assertRaises(ValueError): windows_fixture.parse("<Event/>")
class Cloud(unittest.TestCase):
 def test_review(self): self.assertEqual(cloud_fixture.change(dict(account="x",tenant="a",action="role_change",result="ok"),dict(account="x",tenant="a")),"REVIEW_CHANGE")
 def test_wrong_scope(self): self.assertEqual(cloud_fixture.change(dict(account="x",tenant="b"),dict(account="x",tenant="a")),"REJECT_SCOPE")
 def test_ticket(self): self.assertEqual(cloud_fixture.change(dict(account="x",tenant="a",action="role_change",result="ok",approved_ticket="t"),dict(account="x",tenant="a")),"MATCH_TICKET_REVIEW")
 def test_failure(self): self.assertEqual(cloud_fixture.change(dict(account="x",tenant="a",action="role_change",result="error"),dict(account="x",tenant="a")),"NOT_CONFIRMED")
class Privacidad(unittest.TestCase):
 def test_drop(self): self.assertEqual(privacidad.minimize({"event_id":"x","document":"fake"}),{"event_id":"x"})
 def test_type(self): self.assertEqual(privacidad.minimize({"event_id":["x"]}),{})
 def test_size(self): self.assertEqual(privacidad.minimize({"event_id":"a"*129}),{})
class Hipotesis(unittest.TestCase):
 def test_supported(self): self.assertEqual(hipotesis.assess(["a"],{"a":"SUPPORT"})["status"],"SUPPORTED_CANDIDATE")
 def test_unknown(self): self.assertEqual(hipotesis.assess(["a","b"],{"a":"SUPPORT"})["status"],"INSUFFICIENT")
 def test_conflict(self): self.assertEqual(hipotesis.assess(["a","b"],{"a":"SUPPORT","b":"CONTRADICT"})["status"],"REVIEW_CONTRADICTION")
 def test_empty(self):
  with self.assertRaises(ValueError): hipotesis.assess([], {})
class Rpo(unittest.TestCase):
 def test_values(self): self.assertEqual(rpo.evaluate(T,"2026-12-26T11:59:00Z",T1,60,60),{"rpo_seconds":60.0,"rto_seconds":60.0,"rpo_ok":True,"rto_ok":True})
 def test_goal(self): self.assertFalse(rpo.evaluate(T,"2026-12-26T11:59:00Z",T1,59,59)["rto_ok"])
 def test_order(self):
  with self.assertRaises(ValueError): rpo.evaluate(T,T1,T1,60,60)
class Cadena(unittest.TestCase):
 def test_select(self): self.assertEqual(cadena_backup.select(10,[{"id":"a","start":11,"end":15,"verified":True}],13),["a"])
 def test_gap(self):
  with self.assertRaises(ValueError): cadena_backup.select(10,[{"id":"a","start":12,"end":15,"verified":True}],13)
 def test_unverified(self):
  with self.assertRaises(ValueError): cadena_backup.select(10,[{"id":"a","start":11,"end":15,"verified":False}],13)
 def test_target(self):
  with self.assertRaises(ValueError): cadena_backup.select(10,[],13)
class Backup(unittest.TestCase):
 def setUp(self): self.a=sqlite3.connect(":memory:");self.b=sqlite3.connect(":memory:");self.addCleanup(self.a.close);self.addCleanup(self.b.close);backup_sqlite.init(self.a)
 def test_restore(self):
  expected=self.a.execute("SELECT tenant,id,status FROM documents").fetchall();self.assertTrue(backup_sqlite.backup(self.a,self.b));self.assertTrue(backup_sqlite.verify(self.b,expected)["same"])
 def test_same(self):
  with self.assertRaises(ValueError): backup_sqlite.backup(self.a,self.a)
 def test_wrong_state(self):
  backup_sqlite.backup(self.a,self.b);self.assertFalse(backup_sqlite.verify(self.b,[])["same"])
 def test_isolation_of_copy(self):
  backup_sqlite.backup(self.a,self.b);self.a.execute("UPDATE documents SET status='changed'");self.a.commit();self.assertEqual(self.b.execute("SELECT COUNT(*) FROM documents WHERE status='changed'").fetchone()[0],0)
class Replay(unittest.TestCase):
 def setUp(self):
  self.c=sqlite3.connect(":memory:");self.addCleanup(self.c.close);replay.init(self.c);self.e=json.loads((ROOT/"fixtures/restore-events.json").read_text())
 def test_target(self): self.assertEqual(replay.apply(self.c,"a",self.e,2),2);self.assertEqual(self.c.execute("SELECT value FROM state").fetchone()[0],"signed")
 def test_rollback(self):
  with self.assertRaises(ValueError): replay.apply(self.c,"a",self.e[:1],2)
  self.assertEqual(self.c.execute("SELECT COUNT(*) FROM state").fetchone()[0],0)
 def test_gap(self):
  with self.assertRaises(ValueError): replay.apply(self.c,"a",self.e[1:],3)
 def test_scope(self):
  with self.assertRaises(ValueError): replay.apply(self.c,"b",self.e,2)
 def test_resume(self): replay.apply(self.c,"a",self.e,2);self.assertEqual(replay.apply(self.c,"a",self.e[2:],3),3)
class RestoreFiles(unittest.TestCase):
 def test_roundtrip(self):
  f={"config.json":b"{}","document.txt":b"own"};self.assertEqual(restore_files.unpack(restore_files.pack(f)),f)
 def test_disallowed(self):
  with self.assertRaises(ValueError): restore_files.pack({"other":b"x"})
 def test_size(self):
  with self.assertRaises(ValueError): restore_files.pack({"document.txt":b"x"*4097})
 def test_link(self):
  with io.BytesIO() as b:
   with tarfile.open(fileobj=b,mode="w") as t:
    i=tarfile.TarInfo("document.txt");i.type=tarfile.SYMTYPE;i.linkname="config.json";t.addfile(i)
   with self.assertRaises(ValueError): restore_files.unpack(b.getvalue())
class TenantRestore(unittest.TestCase):
 def test_missing(self): self.assertEqual(tenant_restore.check([{"tenant":"a","id":"1"}],[])["missing"],[("a","1")])
 def test_wrong_tenant(self): self.assertEqual(tenant_restore.check([{"tenant":"a","id":"1"}],[("b","1")])["unexpected"],[("b","1")])
 def test_duplicate(self): self.assertEqual(tenant_restore.check([{"tenant":"a","id":"1"}]*2,[("a","1")])["duplicate"],[("a","1")])
 def test_ok(self): self.assertEqual(tenant_restore.check([{"tenant":"a","id":"1"}],[("a","1")]),{"missing":[],"unexpected":[],"duplicate":[]})
class Servicio(unittest.TestCase):
 def test_hold(self): self.assertEqual(servicio.gate({"integrity":True})["state"],"HOLD")
 def test_candidate(self):
  c={k:True for k in ["integrity","functional","tenant_negative","auth_negative","monitoring","rollback","owner"]};self.assertEqual(servicio.gate(c)["state"],"RECOVERY_CANDIDATE")
 def test_type(self): self.assertIn("integrity",servicio.gate({"integrity":1})["missing"])
class Metricas(unittest.TestCase):
 def test_average(self): self.assertEqual(metricas.times([{"detected":T,"acknowledged":T1}])["mean_ack_seconds"],60)
 def test_empty(self): self.assertIsNone(metricas.times([])["mean_ack_seconds"])
 def test_reversed(self): self.assertEqual(metricas.times([{"detected":T1,"acknowledged":T}])["unknown"],1)
 def test_missing(self): self.assertEqual(metricas.times([{"detected":T}])["unknown"],1)
class Comunicacion(unittest.TestCase):
 def test_draft(self): self.assertEqual(comunicacion.summarize("c",[{"text":"denied","evidence":"e1"}],["possible"],["impact"],[])["status"],"DRAFT_REVIEW")
 def test_evidence(self):
  with self.assertRaises(ValueError): comunicacion.summarize("c",[{"text":"claim"}],[],[],[])
 def test_separation(self): self.assertEqual(comunicacion.summarize("c",[],["x"],["y"],[])["facts"],[])
class Acciones(unittest.TestCase):
 def setUp(self): self.c=sqlite3.connect(":memory:");self.addCleanup(self.c.close);acciones.init(self.c)
 def test_update(self): self.assertEqual(acciones.advance(self.c,"a1","a",0,"PROPOSED","APPROVED"),"UPDATED")
 def test_scope(self): self.assertEqual(acciones.advance(self.c,"a1","b",0,"PROPOSED","APPROVED"),"STALE_OR_SCOPE")
 def test_invalid(self): self.assertEqual(acciones.advance(self.c,"a1","a",0,"PROPOSED","CLOSED"),"INVALID")
 def test_replay(self): acciones.advance(self.c,"a1","a",0,"PROPOSED","APPROVED");self.assertEqual(acciones.advance(self.c,"a1","a",0,"PROPOSED","APPROVED"),"STALE_OR_SCOPE")
class Causa(unittest.TestCase):
 def test_pending(self): self.assertEqual(causa.closure([{"id":"x","owner":"a"}])["pending"],["x"])
 def test_ready(self): self.assertEqual(causa.closure([{"id":"x","owner":"a","due":T,"retest":True,"evidence":"e"}])["state"],"REVIEW_CLOSE")
 def test_empty(self): self.assertEqual(causa.closure([])["state"],"PENDING")
class Integrador(unittest.TestCase):
 def test_reconciliation(self):
  x=integrador.run();self.assertEqual(x["inputs"],x["new"]+x["duplicate"]+x["conflict"]+x["rejected"])
 def test_counts(self): self.assertEqual((integrador.run()["new"],integrador.run()["duplicate"],integrador.run()["conflict"],integrador.run()["rejected"]),(5,1,1,2))
 def test_association(self): self.assertEqual(integrador.run()["associations"],1)
 def test_restore(self): self.assertEqual(integrador.run()["recovery"],"HOLD")
 def test_tenant(self): self.assertEqual(integrador.run()["tenant_a"],4)
import restore_disk,reconciliacion
class RestoreDisk(unittest.TestCase):
 def test_wal(self):
  with tempfile.TemporaryDirectory() as d:
   r=restore_disk.run(d);self.assertEqual(r["mode"],"wal");self.assertEqual(r["integrity"],"ok")
 def test_restore(self):
  with tempfile.TemporaryDirectory() as d:
   r=restore_disk.run(d);self.assertEqual((r["origin"],r["restore"]),(3,2))
 def test_no_overwrite(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"origin.sqlite";p.write_bytes(b"own")
   with self.assertRaises(FileExistsError): restore_disk.run(d)
   self.assertEqual(p.read_bytes(),b"own")
 def test_hash(self):
  with tempfile.TemporaryDirectory() as d:
   r=restore_disk.run(d);self.assertEqual(r["sha256"],huella.sha((Path(d)/"restore.sqlite").read_bytes()))
class Reconciliacion(unittest.TestCase):
 def test_total(self): self.assertEqual(reconciliacion.totals([{"tenant":"a","units":2},{"tenant":"a","units":3}]),{"a":(2,5)})
 def test_mismatch(self): self.assertEqual(reconciliacion.compare([{"tenant":"a","units":2}],[{"tenant":"a","units":3}]),["a"])
 def test_cross(self): self.assertEqual(reconciliacion.compare([{"tenant":"a","units":2}],[{"tenant":"b","units":2}]),["a","b"])
 def test_type(self):
  with self.assertRaises(ValueError): reconciliacion.totals([{"tenant":"a","units":2.0}])
