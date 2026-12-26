import json,sqlite3,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"codigo"))
import eventos,ingesta,almacen,cola,capacidad,tiempo,mapping,retencion,decodificador,reglas,ventanas,fim,salud,pcap_aula,eve,flujo,firma,threshold,perdidas,cobertura,correlacion,acceso,privacidad,medicion,replay,snapshot,ips,release,alertas,controles,topologia,bulk,integrador
TS="2026-12-26T12:00:00Z"
B={"source":"app","tenant":"a","asset":"host","sensor":"s"}
E={"timestamp":TS,"event_id":"1","event_type":"auth","outcome":"denied"}
def norm(e=E,b=B): return eventos.normalize("app",e,b,TS)
class Eventos(unittest.TestCase):
    def test_timestamp(self): self.assertEqual(eventos.utc("2026-12-26T09:00:00-03:00"),eventos.utc(TS))
    def test_naive(self):
        with self.assertRaises(ValueError): eventos.utc("2026-12-26T12:00:00")
    def test_id(self): self.assertEqual(norm()["id"],norm(dict(E,outcome="allowed"))["id"])
    def test_hash(self): self.assertNotEqual(norm()["payload_hash"],norm(dict(E,outcome="allowed"))["payload_hash"])
    def test_binding(self):
        with self.assertRaises(ValueError): norm(dict(E,tenant="b"))
    def test_wrong_source(self):
        with self.assertRaises(ValueError): norm(E,dict(B,source="eve"))
    def test_no_id(self):
        with self.assertRaises(ValueError): norm(dict(E,event_id=""))
class Ingesta(unittest.TestCase):
    def test_good(self): self.assertEqual(ingesta.parse(['{"x":1}'])[0],[(1,{"x":1})])
    def test_malformed(self): self.assertEqual(len(ingesta.parse(["{"])[1]),1)
    def test_duplicate_key(self): self.assertEqual(len(ingesta.parse(['{"x":1,"x":2}'])[1]),1)
    def test_nan(self): self.assertEqual(len(ingesta.parse(['{"x":NaN}'])[1]),1)
    def test_root(self): self.assertEqual(len(ingesta.parse(["[]"])[1]),1)
    def test_bytes(self): self.assertEqual(len(ingesta.parse(['{"é":1}'],7)[1]),1)
class Almacen(unittest.TestCase):
    def setUp(self): self.c=sqlite3.connect(":memory:"); almacen.init(self.c); self.addCleanup(self.c.close)
    def test_insert(self): self.assertEqual(almacen.insert(self.c,norm()),"INSERTED")
    def test_duplicate(self): almacen.insert(self.c,norm()); self.assertEqual(almacen.insert(self.c,norm()),"DUPLICATE")
    def test_conflict(self):
        almacen.insert(self.c,norm()); self.assertEqual(almacen.insert(self.c,norm(dict(E,outcome="allowed"))),"CONFLICT")
        self.assertEqual(self.c.execute("SELECT COUNT(*) FROM conflicts").fetchone()[0],1)
    def test_scope(self):
        almacen.insert(self.c,norm()); self.assertFalse(almacen.query(self.c,"b","2026-12-26","2026-12-27"))
    def test_injection_text(self):
        almacen.insert(self.c,norm()); self.assertFalse(almacen.query(self.c,"a' OR 1=1 --","2026-12-26","2026-12-27"))
    def test_reversed(self):
        with self.assertRaises(ValueError): almacen.query(self.c,"a","z","a")
class Cola(unittest.TestCase):
    def test_loss(self): self.assertEqual(cola.run([9],5,2)[-1],{"pending":3,"lost":4,"processed":2})
    def test_recovery(self): self.assertEqual(cola.run([5,0,0],5,2)[-1]["pending"],0)
    def test_zero(self): self.assertEqual(cola.run([1],0,0)[0]["lost"],1)
    def test_invalid(self):
        with self.assertRaises(ValueError): cola.run([-1],5,2)
class Capacidad(unittest.TestCase):
    def test_calculation(self): self.assertAlmostEqual(capacidad.budget(50,1000,30,1.2,1,.2)["provisioned_gb"],388.8)
    def test_replica(self): self.assertEqual(capacidad.budget(1,1,1,1,1,0)["indexed_gb"],2*capacidad.budget(1,1,1,1,0,0)["indexed_gb"])
    def test_zero(self): self.assertEqual(capacidad.budget(0,1,1,1,0,0)["raw_gb"],0)
    def test_headroom(self):
        with self.assertRaises(ValueError): capacidad.budget(1,1,1,1,0,1)
class Tiempo(unittest.TestCase):
    def test_in(self): self.assertEqual(tiempo.classify(TS,TS,60,30)["state"],"IN_WINDOW")
    def test_late(self): self.assertEqual(tiempo.classify(TS,"2026-12-26T12:01:30Z",60,30)["state"],"LATE")
    def test_clock(self): self.assertEqual(tiempo.classify(TS,"2026-12-26T11:59:59Z",60,30)["state"],"CLOCK_REVIEW")
    def test_invalid(self):
        with self.assertRaises(ValueError): tiempo.classify(TS,TS,0,0)
class Mapping(unittest.TestCase):
    def test_valid(self): self.assertTrue(mapping.validate({"ip":"192.0.2.1","t":TS,"s":"x","n":1},{"ip":"ip","t":"date","s":"keyword","n":"long"}))
    def test_wrong_type(self):
        with self.assertRaises(ValueError): mapping.validate({"n":"1"},{"n":"long"})
    def test_boolean(self):
        with self.assertRaises(ValueError): mapping.validate({"n":True},{"n":"long"})
    def test_overflow(self):
        with self.assertRaises(ValueError): mapping.validate({"n":2**63},{"n":"long"})
    def test_unknown(self):
        with self.assertRaises(ValueError): mapping.validate({"x":1},{})
    def test_ip(self):
        with self.assertRaises(ValueError): mapping.validate({"ip":"invalid"},{"ip":"ip"})
class Retencion(unittest.TestCase):
    def test_hold(self): self.assertEqual(retencion.decide(99,30,True,True),"HOLD")
    def test_backup(self): self.assertEqual(retencion.decide(30,30,False,False),"VERIFY_BACKUP")
    def test_ready(self): self.assertEqual(retencion.decide(30,30,False,True),"REVIEW_DELETE")
    def test_keep(self): self.assertEqual(retencion.decide(29,30,False,True),"KEEP")
class Decodificador(unittest.TestCase):
    def test_valid(self): self.assertEqual(decodificador.decode("LAB26 event=auth result=denied actor=aula")["actor"],"aula")
    def test_not_matching(self): self.assertIsNone(decodificador.decode("LAB26 event=other result=denied actor=aula"))
    def test_trailing(self): self.assertIsNone(decodificador.decode("LAB26 event=auth result=denied actor=aula other=x"))
    def test_len(self): self.assertIsNone(decodificador.decode("LAB26 event=auth result=denied actor="+"a"*33))
class Reglas(unittest.TestCase):
    def test_match(self): self.assertEqual(reglas.rule(norm())["id"],100260)
    def test_allowed(self): self.assertIsNone(reglas.rule(norm(dict(E,outcome="allowed"))))
    def test_eve(self): self.assertEqual(reglas.rule({"source":"eve","kind":"alert"})["id"],100262)
    def test_host(self): self.assertIsNone(reglas.rule({"source":"wazuh","kind":"host_alert"}))
class Ventanas(unittest.TestCase):
    def setUp(self): self.e=[{"tenant":"a","actor":"x","id":str(i),"t":t} for i,t in enumerate([0,10,20])]
    def test_match(self): self.assertEqual(len(ventanas.correlate(self.e,3,20)),1)
    def test_old(self): self.assertFalse(ventanas.correlate(self.e,3,19))
    def test_duplicate(self): self.assertFalse(ventanas.correlate([self.e[0]]*3,3,20))
    def test_tenant(self): self.e[1]["tenant"]="b"; self.assertFalse(ventanas.correlate(self.e,3,20))
    def test_actor(self): self.e[1]["actor"]="y"; self.assertFalse(ventanas.correlate(self.e,3,20))
class Fim(unittest.TestCase):
    def test_change(self): self.assertEqual(fim.diff(fim.manifest({"x":b"a"}),fim.manifest({"x":b"b"}))["changed"],["x"])
    def test_add(self): self.assertEqual(fim.diff({},fim.manifest({"x":b"a"}))["new"],["x"])
    def test_missing(self): self.assertEqual(fim.diff(fim.manifest({"x":b"a"}),{})["missing"],["x"])
    def test_equal(self): self.assertEqual(fim.diff({"a":"x"},{"a":"x"}),{"new":[],"missing":[],"changed":[]})
class Salud(unittest.TestCase):
    def test_missing(self): self.assertEqual(salud.status(100,None,30,0),"UNKNOWN")
    def test_blind(self): self.assertEqual(salud.status(100,39,30,0),"BLIND")
    def test_boundary(self): self.assertEqual(salud.status(100,40,30,0),"HEARTBEAT_OK")
    def test_loss(self): self.assertEqual(salud.status(100,90,30,1),"DEGRADED")
    def test_future(self): self.assertEqual(salud.status(100,101,30,0),"CLOCK_REVIEW")
class Pcap(unittest.TestCase):
    def test_roundtrip(self): self.assertEqual(pcap_aula.read(pcap_aula.pcap()),[pcap_aula.MARKER,b"LAB26-CONTROL"])
    def test_checksum(self): self.assertEqual(pcap_aula.checksum(pcap_aula.frame(b"x")[14:34]),0)
    def test_truncated(self):
        with self.assertRaises(ValueError): pcap_aula.read(pcap_aula.pcap()[:-1])
    def test_bad_checksum(self):
        b=bytearray(pcap_aula.pcap()); b[40+22]^=1
        with self.assertRaises(ValueError): pcap_aula.read(b)
    def test_write(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"own.pcap"; pcap_aula.write(p); self.assertEqual(p.read_bytes(),pcap_aula.pcap())
            with self.assertRaises(FileExistsError): pcap_aula.write(p)
class Eve(unittest.TestCase):
    def setUp(self): self.e=json.loads((ROOT/"fixtures/eve.jsonl").read_text().splitlines()[0])
    def test_precision(self): self.assertEqual(eve.project(self.e,"s","boot")["key"][-1],"9007199254740993")
    def test_scope(self): self.assertNotEqual(eve.project(self.e,"s","a")["key"],eve.project(self.e,"s","b")["key"])
    def test_payload(self): self.e["payload"]="private"; self.assertNotIn("payload",eve.project(self.e,"s","a"))
    def test_bad_id(self):
        with self.assertRaises(ValueError): eve.project(dict(self.e,flow_id=1.0),"s","a")
    def test_action(self): self.assertEqual(eve.project(self.e,"s","a")["action"],"allowed")
class Flujo(unittest.TestCase):
    def test_bidirectional(self): self.assertEqual(flujo.key("192.0.2.1",1,"192.0.2.2",2,"UDP"),flujo.key("192.0.2.2",2,"192.0.2.1",1,"UDP"))
    def test_protocol(self): self.assertNotEqual(flujo.key("192.0.2.1",1,"192.0.2.2",2,"UDP"),flujo.key("192.0.2.1",1,"192.0.2.2",2,"TCP"))
    def test_port(self):
        with self.assertRaises(ValueError): flujo.key("192.0.2.1",-1,"192.0.2.2",2,"UDP")
    def test_family(self):
        with self.assertRaises(ValueError): flujo.key("192.0.2.1",1,"2001:db8::1",2,"UDP")
class Firma(unittest.TestCase):
    def test_marker(self): self.assertTrue(firma.match(b"LAB26-CANARY"))
    def test_control(self): self.assertFalse(firma.match(b"LAB26-CONTROL"))
    def test_empty(self): self.assertFalse(firma.match(b""))
class Threshold(unittest.TestCase):
    def test_limit(self): self.assertEqual(threshold.limit([0,1,2],2,10),[True,True,False])
    def test_boundary(self): self.assertEqual(threshold.limit([9,10],1,10),[True,True])
    def test_invalid(self):
        with self.assertRaises(ValueError): threshold.limit([1],0,10)
class Perdidas(unittest.TestCase):
    def test_delta(self): self.assertEqual(perdidas.delta({"n":10},{"n":15}),{"n":5})
    def test_reset(self): self.assertIsNone(perdidas.delta({"n":10},{"n":1}))
    def test_ratio(self): self.assertAlmostEqual(perdidas.ratio(90,10),.1)
    def test_no_traffic(self): self.assertIsNone(perdidas.ratio(0,0))
class Cobertura(unittest.TestCase):
    def test_visible(self): self.assertEqual(cobertura.assess(["a"],{"a":True}),{"a":"VISIBLE"})
    def test_blind(self): self.assertEqual(cobertura.assess(["a"],{"a":False}),{"a":"BLIND"})
    def test_unknown(self): self.assertEqual(cobertura.assess(["a"],{}),{"a":"UNKNOWN"})
class Correlacion(unittest.TestCase):
    def setUp(self):
        self.h=[dict(tenant="a",asset="host",t=10,id="h")]; self.n=[dict(tenant="a",sensor="net",ip="192.0.2.1",t=15,id="n")]; self.b={("a","net","192.0.2.1"):"host"}
    def test_same(self): self.assertEqual(correlacion.join(self.h,self.n,self.b,5),[("h","n")])
    def test_other_tenant(self): self.n[0]["tenant"]="b"; self.assertFalse(correlacion.join(self.h,self.n,self.b,5))
    def test_window(self): self.assertFalse(correlacion.join(self.h,self.n,self.b,4))
    def test_no_binding(self): self.assertFalse(correlacion.join(self.h,self.n,{},5))
class Acceso(unittest.TestCase):
    def test_tenant(self): self.assertEqual(acceso.visible([{"id":"a","tenant":"a"},{"id":"b","tenant":"b"}],{"tenants":["a"]},"a"),[{"id":"a","tenant":"a"}])
    def test_reject(self):
        with self.assertRaises(PermissionError): acceso.visible([],{"tenants":["a"]},"b")
    def test_drop_field(self): self.assertNotIn("secret",acceso.visible([{"tenant":"a","secret":"x"}],{"tenants":["a"]},"a")[0])
class Privacidad(unittest.TestCase):
    def test_allowed(self): self.assertEqual(privacidad.project({"event_id":"1","document":"x"}),{"event_id":"1"})
    def test_nested(self): self.assertEqual(privacidad.project({"event_id":{"x":1}}),{})
    def test_bool(self): self.assertEqual(privacidad.project({"event_id":True}),{})
class Medicion(unittest.TestCase):
    def test_matrix(self): self.assertEqual(medicion.scores([(True,True),(True,False),(False,True),(False,False)])["recall"],.5)
    def test_unknown(self): self.assertEqual(medicion.scores([(True,None)])["unknown"],1)
    def test_empty(self): self.assertIsNone(medicion.scores([])["precision"])
    def test_fn(self): self.assertEqual(medicion.scores([(False,True)])["fn"],1)
class Replay(unittest.TestCase):
    def test_slice(self): self.assertEqual(replay.resume([1,2,3],1,1),([2],2))
    def test_end(self): self.assertEqual(replay.resume([1],1,9),([],1))
    def test_bad(self):
        with self.assertRaises(ValueError): replay.resume([1],2,2)
class Snapshot(unittest.TestCase):
    def test_real(self):
        from contextlib import closing
        with closing(sqlite3.connect(":memory:")) as a,closing(sqlite3.connect(":memory:")) as b:
            a.execute("CREATE TABLE x (n INT)");a.execute("INSERT INTO x VALUES (1)");a.commit();self.assertTrue(snapshot.copy(a,b));self.assertEqual(b.execute("SELECT n FROM x").fetchone(),(1,))
class Ips(unittest.TestCase):
    def test_ids(self): self.assertEqual(ips.proposal(False,"open",False,None,None,False),"IDS_ONLY")
    def test_hold(self): self.assertEqual(ips.proposal(True,"closed",True,"a",None,True),"HOLD")
    def test_review(self): self.assertEqual(ips.proposal(True,"closed",True,"a","r",True),"REVIEW_ONLY")
    def test_policy(self):
        with self.assertRaises(ValueError): ips.proposal(True,"unknown",True,"a","r",True)
class Release(unittest.TestCase):
    def test_revision(self): self.assertEqual(release.release(1,1,True,True,True,True),"INVALID_REVISION")
    def test_negative(self): self.assertEqual(release.release(1,2,True,False,True,True),"HOLD")
    def test_candidate(self): self.assertEqual(release.release(1,2,True,True,True,True),"STAGING_CANDIDATE")
class Alertas(unittest.TestCase):
    def test_dedup(self):
        e=dict(tenant="a",asset="x",rule_id=1,window="12",event_id="1")
        self.assertEqual(len(next(iter(alertas.group([e,e]).values()))),1)
    def test_scope(self):
        e=dict(tenant="a",asset="x",rule_id=1,window="12",event_id="1")
        self.assertEqual(len(alertas.group([e,dict(e,tenant="b")])),2)
class Controles(unittest.TestCase):
    def test_pass(self): self.assertEqual(controles.evaluate(["x"],{"x":True})["x"],"PASS")
    def test_fail(self): self.assertEqual(controles.evaluate(["x"],{"x":False})["x"],"FAIL")
    def test_unknown(self): self.assertEqual(controles.evaluate(["x"],{})["x"],"UNKNOWN")
class Topologia(unittest.TestCase):
    def test_unexpected(self): self.assertEqual(topologia.review(["agent-manager"],["agent-manager","public-index"])["unexpected"],["public-index"])
    def test_missing(self): self.assertEqual(topologia.review(["agent-manager"],[])["missing"],["agent-manager"])
class Bulk(unittest.TestCase):
    def test_partial(self): self.assertEqual(bulk.classify([{"status":201,"id":"a"},{"status":429,"id":"b"},{"status":400,"id":"c"}]),{"ok":["a"],"retry":["b"],"reject":["c"]})
    def test_bad(self):
        with self.assertRaises(ValueError): bulk.classify([{"status":True,"id":"a"}])
    def test_conflict(self): self.assertEqual(bulk.classify([{"status":409,"id":"a"}])["reject"],["a"])
class Integrador(unittest.TestCase):
    def test_counts(self): self.assertEqual(integrador.run()["counts"],{"INSERTED":5,"DUPLICATE":1,"CONFLICT":1,"REJECTED":2})
    def test_tenant(self): self.assertEqual(integrador.run()["tenant_a_rows"],4)
    def test_alerts(self): self.assertEqual(integrador.run()["alerts"],3)
    def test_groups(self): self.assertEqual(integrador.run()["groups"],2)
    def test_pcap(self): self.assertEqual(integrador.run()["marker"],[True,False])
class Referencia(unittest.TestCase):
    def test_xml(self):
        import xml.etree.ElementTree as ET
        root=ET.parse(ROOT/"referencia/wazuh-local-rules.xml").getroot()
        ids=[r.attrib["id"] for r in root.findall("rule")]
        self.assertEqual(len(ids),len(set(ids)))
        self.assertTrue(all(100000<=int(i)<=120000 for i in ids))
    def test_xml_paths(self):
        import xml.etree.ElementTree as ET
        root=ET.parse(ROOT/"referencia/wazuh-agent-localfile.xml")
        self.assertTrue(all(x.text.startswith("/var/log/lab26/") for x in root.findall(".//location")))
    def test_fim_scope(self):
        import xml.etree.ElementTree as ET
        root=ET.parse(ROOT/"referencia/wazuh-fim.xml")
        self.assertEqual(root.find(".//directories").text,"/opt/lab26/fixtures")
    def test_index(self):
        obj=json.loads((ROOT/"referencia/index-template.json").read_text())
        self.assertEqual(obj["template"]["mappings"]["properties"]["flow_id"]["type"],"keyword")
        self.assertEqual(obj["template"]["mappings"]["dynamic"],"strict")
    def test_query_scope(self):
        for name in ("query-denied.json","query-health.json"):
            query=json.loads((ROOT/"referencia"/name).read_text())
            self.assertIn({"term":{"tenant":"a"}},query["query"]["bool"]["filter"])
    def test_marker(self):
        self.assertIn('content:"LAB26-CANARY"',(ROOT/"referencia/suricata-lab.rules").read_text())
    def test_hex(self):
        self.assertEqual(bytes.fromhex((ROOT/"fixtures/pcap-aula.hex").read_text()),pcap_aula.pcap())
