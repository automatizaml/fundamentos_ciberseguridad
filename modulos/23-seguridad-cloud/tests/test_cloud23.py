import sys,unittest,json,copy
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"codigo"))
import responsabilidad,inventario,guardrails,iam,delegacion,federacion,acceso_admin,cidr,rutas,firewall,flujos,metadatos,egreso,objetos,enlace,envelope,llaves,rotacion,retencion,datos,audit,postura,plan,drift,state,disponibilidad,failover,continuidad,restore,presupuesto,incidente,gate
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
class Responsabilidad(unittest.TestCase):
    def test_guest(self):self.assertEqual(responsabilidad.owner("vps","guest"),"cliente")
    def test_paas(self):self.assertEqual(responsabilidad.owner("paas","guest"),"proveedor")
    def test_saas(self):self.assertEqual(responsabilidad.owner("saas","datos"),"compartida")
    def test_missing(self):self.assertEqual(responsabilidad.owner("vps","backup"),"NO_DEFINIDO")
class Inventario(unittest.TestCase):
    def test_base(self):self.assertEqual(inventario.check(inventario.RES),[])
    def test_missing(self):self.assertIn("dependencia",inventario.check(inventario.RES[:1]))
    def test_owner(self):self.assertIn("metadatos",inventario.check([inventario.RES[0]|{"owner":""},inventario.RES[1]]))
    def test_duplicate(self):self.assertIn("identidad",inventario.check(inventario.RES*2))
    def test_environment(self):self.assertIn("cruce_entorno",inventario.check([inventario.RES[0],inventario.RES[1]|{"env":"dev"}]))
class Guardrails(unittest.TestCase):
    def test_read(self):self.assertTrue(guardrails.check("read","dev-aula",False))
    def test_deploy(self):self.assertTrue(guardrails.check("deploy","prod-aula",True))
    def test_explicit(self):self.assertFalse(guardrails.check("disable-audit","prod-aula",True))
    def test_approval(self):self.assertFalse(guardrails.check("deploy","prod-aula",False))
    def test_target(self):self.assertFalse(guardrails.check("deploy","other",True))
class IAM(unittest.TestCase):
    r=dict(principal="api",action="Get",resource="doc-a",env="prod")
    b={("Get","doc-a")}
    def test_allow(self):self.assertEqual(iam.decide(iam.RULES,self.r,self.b,{"Get"}),"ALLOW")
    def test_explicit(self):self.assertEqual(iam.decide(iam.RULES+[iam.RULES[0]|{"effect":"Deny"}],self.r,self.b,{"Get"}),"EXPLICIT_DENY")
    def test_implicit(self):self.assertEqual(iam.decide(iam.RULES,self.r|{"principal":"other"},self.b,{"Get"}),"IMPLICIT_DENY")
    def test_boundary(self):self.assertEqual(iam.decide(iam.RULES,self.r,set(),{"Get"}),"LIMIT_DENY")
    def test_org(self):self.assertEqual(iam.decide(iam.RULES,self.r,self.b,set()),"LIMIT_DENY")
    def test_shape(self):self.assertEqual(iam.decide(iam.RULES,{},self.b,{"Get"}),"DENY")
    def test_matrix(self):
        for allow in [False,True]:
            for deny in [False,True]:
                for boundary in [False,True]:
                    for org in [False,True]:
                        rules=([iam.RULES[0]] if allow else [])+([iam.RULES[0]|{"effect":"Deny"}] if deny else [])
                        exp="EXPLICIT_DENY" if deny else "LIMIT_DENY" if not boundary or not org else "ALLOW" if allow else "IMPLICIT_DENY"
                        with self.subTest(a=allow,d=deny,b=boundary,o=org):self.assertEqual(iam.decide(rules,self.r,self.b if boundary else set(),{"Get"} if org else set()),exp)
class Delegacion(unittest.TestCase):
    def test_live(self):self.assertTrue(delegacion.demo()["vigente"])
    def test_expiry(self):self.assertFalse(delegacion.demo()["vencida"])
    def test_scope(self):self.assertFalse(delegacion.demo()["otra"])
    def test_mfa(self):self.assertTrue(delegacion.demo()["sin_mfa"])
    def test_ttl(self):self.assertIsNone(delegacion.assume("operator","deploy",True,True,100,901))
    def test_future(self):self.assertFalse(delegacion.authorize(delegacion.assume("operator","deploy",True,True,100,30),"deploy-aula",99))
class Federacion(unittest.TestCase):
    def setUp(self):self.p,self.c,self.s=federacion.fixture()
    def test_valid(self):self.assertTrue(federacion.verify(self.p,self.c,self.s,150))
    def test_expiry(self):self.assertFalse(federacion.verify(self.p,self.c,self.s,200))
    def test_audience(self):self.assertFalse(federacion.verify(self.p,self.c|{"aud":"otro"},self.s,150))
    def test_subject(self):self.assertFalse(federacion.verify(self.p,self.c|{"sub":"otro"},self.s,150))
    def test_wrong_key(self):self.assertFalse(federacion.verify(Ed25519PrivateKey.generate().public_key(),self.c,self.s,150))
    def test_changed(self):self.assertFalse(federacion.verify(self.p,self.c|{"exp":201},self.s,150))
    def test_future(self):self.assertFalse(federacion.verify(self.p,self.c,self.s,99))
class AccesoAdmin(unittest.TestCase):
    def test_allow(self):self.assertEqual(acceso_admin.demo()["normal"],"ALLOW")
    def test_expired(self):self.assertEqual(acceso_admin.demo()["vencido"],"DENY")
    def test_emergency(self):self.assertEqual(acceso_admin.demo()["emergencia"],"REGISTRAR_EMERGENCIA")
    def test_no_mfa(self):self.assertEqual(acceso_admin.decide("custodio","recover",True,False,20,10,True),"DENY")
class CIDR(unittest.TestCase):
    def test_valid(self):self.assertTrue(cidr.demo()["validas"])
    def test_overlap(self):self.assertFalse(cidr.demo()["solapadas"])
    def test_outside(self):self.assertFalse(cidr.validate("10.42.0.0/16",["10.43.0.0/24"]))
    def test_family(self):self.assertFalse(cidr.validate("10.42.0.0/16",["2001:db8::/64"]))
    def test_count(self):self.assertEqual(cidr.demo()["total_ipv4"],256)
class Rutas(unittest.TestCase):
    def test_specific(self):self.assertEqual(rutas.choose("10.42.30.7"),"private")
    def test_default(self):self.assertEqual(rutas.choose("192.0.2.5"),"nat")
    def test_ipv6(self):self.assertEqual(rutas.choose("2001:db8:1::5"),"local-v6")
    def test_no_route(self):self.assertIsNone(rutas.choose("192.0.2.1",[]))
    def test_ambiguous(self):self.assertIsNone(rutas.choose("192.0.2.1",[("192.0.2.0/24","a"),("192.0.2.0/24","b")]))
class Firewall(unittest.TestCase):
    def test_acl_allow(self):self.assertTrue(firewall.nacl("192.0.2.5",443))
    def test_acl_order(self):self.assertFalse(firewall.nacl("192.0.2.70",443))
    def test_acl_port(self):self.assertFalse(firewall.nacl("192.0.2.5",22))
    def test_sg_db(self):self.assertFalse(firewall.sg("proxy","db",5432))
    def test_return(self):self.assertTrue(firewall.sg("db","api",49152,True))
    def test_new(self):self.assertFalse(firewall.sg("db","api",49152))
class Flujos(unittest.TestCase):
    def test_https(self):self.assertTrue(flujos.allowed("internet","edge",443))
    def test_db(self):self.assertFalse(flujos.allowed("internet","db",5432))
    def test_missing(self):self.assertEqual(len(flujos.evaluate([])["faltan"]),len(flujos.ALLOW))
    def test_extra(self):self.assertEqual(flujos.demo()["drift"]["sobran"],[("internet","db",5432)])
    def test_matrix(self):
        for a in ["internet","edge","api","db","worker"]:
            for b in ["edge","api","db","object","vector"]:
                for p in (443,8080,5432,6333):
                    with self.subTest(a=a,b=b,p=p):self.assertEqual(flujos.allowed(a,b,p),(a,b,p) in flujos.ALLOW)
class Metadatos(unittest.TestCase):
    def test_agent(self):self.assertTrue(metadatos.demo()["agent"])
    def test_app(self):self.assertFalse(metadatos.demo()["app"])
    def test_session(self):self.assertFalse(metadatos.demo()["sin_sesion"])
    def test_operation(self):self.assertFalse(metadatos.access("agent-aula","other","sesion-fixture",True))
class Egreso(unittest.TestCase):
    def test_storage(self):self.assertTrue(egreso.demo()["storage"])
    def test_no_db(self):self.assertFalse(egreso.demo()["db"])
    def test_tls(self):self.assertFalse(egreso.demo()["sin_tls"])
    def test_port(self):self.assertFalse(egreso.allow("worker","llm-aula",80,True))
class Objetos(unittest.TestCase):
    def test_allow(self):self.assertTrue(objetos.demo()["a"])
    def test_cross(self):self.assertFalse(objetos.demo()["cruce"])
    def test_public(self):self.assertFalse(objetos.demo()["publico"])
    def test_delete(self):self.assertFalse(objetos.decide("api-a","a","a/doc-1","delete"))
    def test_unknown(self):self.assertFalse(objetos.decide("api-a","a","a/doc-3","get"))
class Enlace(unittest.TestCase):
    def setUp(self):
        self.k=b"a"*32;self.c={"tenant":"a","object":"a/doc-1","operation":"get","exp":120};self.m=enlace.sign(self.k,self.c)
    def verify(self,c=None,m=None,t="a",o="a/doc-1",op="get",now=119,k=None):
        return enlace.verify(self.k if k is None else k,self.c if c is None else c,self.m if m is None else m,t,o,op,now)
    def test_valid(self):self.assertTrue(self.verify())
    def test_expiry(self):self.assertFalse(self.verify(now=120))
    def test_tenant(self):self.assertFalse(self.verify(t="b"))
    def test_operation(self):self.assertFalse(self.verify(op="delete"))
    def test_key(self):self.assertFalse(self.verify(k=b"b"*32))
    def test_tamper(self):self.assertFalse(self.verify(c=self.c|{"exp":121}))
class Envelope(unittest.TestCase):
    def setUp(self):
        self.k=AESGCM.generate_key(256);self.new=AESGCM.generate_key(256);self.e=envelope.seal(self.k,b"fixture","a","doc-1")
    def test_roundtrip(self):self.assertEqual(envelope.open_envelope(self.k,self.e,"a","doc-1"),b"fixture")
    def test_tenant(self):self.assertTrue(envelope.rejected(lambda:envelope.open_envelope(self.k,self.e,"b","doc-1")))
    def test_key(self):self.assertTrue(envelope.rejected(lambda:envelope.open_envelope(self.new,self.e,"a","doc-1")))
    def test_cipher(self):
        e=self.e|{"cipher":self.e["cipher"][:-1]+bytes([self.e["cipher"][-1]^1])}
        self.assertTrue(envelope.rejected(lambda:envelope.open_envelope(self.k,e,"a","doc-1")))
    def test_rewrap(self):
        r=envelope.rewrap(self.k,self.new,self.e,"a","doc-1");self.assertEqual(r["cipher"],self.e["cipher"]);self.assertEqual(envelope.open_envelope(self.new,r,"a","doc-1"),b"fixture")
    def test_old(self):
        r=envelope.rewrap(self.k,self.new,self.e,"a","doc-1");self.assertTrue(envelope.rejected(lambda:envelope.open_envelope(self.k,r,"a","doc-1")))
    def test_limit(self):
        with self.assertRaises(ValueError):envelope.seal(self.k,b"a"*1025,"a","doc-1")
class Llaves(unittest.TestCase):
    def test_app(self):self.assertTrue(llaves.demo()["app"])
    def test_admin(self):self.assertFalse(llaves.demo()["admin_decrypt"])
    def test_disabled(self):self.assertFalse(llaves.demo()["disabled"])
    def test_no_restore(self):self.assertFalse(llaves.demo()["destroy_sin_restore"])
    def test_destroy(self):self.assertTrue(llaves.destroy("disabled","owner","security",True,20,20))
class Rotacion(unittest.TestCase):
    def test_sequence(self):self.assertEqual(rotacion.demo()["secuencia"],list(rotacion.STATES))
    def test_failed(self):self.assertEqual(rotacion.demo()["fallo_test"],"pending")
    def test_no_revoke(self):self.assertEqual(rotacion.demo()["no_revocar_antes"],"pending")
    def test_no_switch(self):self.assertEqual(rotacion.step("current","switch",True),"current")
class Retencion(unittest.TestCase):
    def test_before(self):self.assertFalse(retencion.demo()["antes"])
    def test_after(self):self.assertTrue(retencion.demo()["despues"])
    def test_hold(self):self.assertFalse(retencion.demo()["hold"])
    def test_role(self):self.assertFalse(retencion.demo()["app"])
class Datos(unittest.TestCase):
    def test_local(self):self.assertTrue(datos.demo()["permitido"])
    def test_backup(self):self.assertFalse(datos.demo()["backup_fuera"])
    def test_unknown(self):self.assertFalse(datos.demo()["sin_conocer"])
    def test_class(self):self.assertFalse(datos.check("otro",["cl-aula"]))
class Audit(unittest.TestCase):
    def test_ok(self):self.assertTrue(audit.demo()["ok"])
    def test_tamper(self):self.assertFalse(audit.demo()["alterado"])
    def test_truncate(self):self.assertFalse(audit.demo()["truncado"])
    def test_reorder(self):self.assertFalse(audit.demo()["reordenado"])
    def test_rebuilt(self):
        a,t=audit.chain([{"action":"a"}]);b,_=audit.chain([{"action":"b"}]);self.assertFalse(audit.verify(b,t))
class Postura(unittest.TestCase):
    def test_known(self):self.assertEqual(postura.demo()["mfa"],"COINCIDE")
    def test_wrong(self):self.assertEqual(postura.demo()["db_publica"],"REVISAR")
    def test_absent(self):self.assertEqual(postura.demo()["backup_restore"],"NO_OBSERVADO")
    def test_type(self):self.assertEqual(postura.check({"mfa":1})["mfa"],"REVISAR")
class Plan(unittest.TestCase):
    def test_good(self):self.assertEqual(plan.check(json.dumps(plan.GOOD)),[])
    def test_destroy(self):self.assertIn("destruccion",plan.demo()["bloquear"])
    def test_public(self):self.assertIn("publico_o_desconocido",plan.demo()["bloquear"])
    def test_missing(self):self.assertIn("cifrado_o_desconocido",plan.demo()["bloquear"])
    def test_duplicate(self):
        with self.assertRaises(ValueError):plan.check('{"resource_changes":[],"resource_changes":[]}')
    def test_quota(self):
        with self.assertRaises(ValueError):plan.check(" "*8193)
class Drift(unittest.TestCase):
    def test_changed(self):self.assertEqual(drift.demo()["changed"],["db.public"])
    def test_missing(self):self.assertEqual(drift.demo()["missing"],["region"])
    def test_extra(self):self.assertEqual(drift.demo()["extra"],["extra"])
    def test_equal(self):self.assertEqual(drift.diff({"a":1},{"a":1}),{"missing":[],"extra":[],"changed":[]})
class State(unittest.TestCase):
    def setUp(self):self.db=state.setup()
    def tearDown(self):self.db.close()
    def test_initial(self):self.assertEqual(state.read(self.db),(0,"baseline"))
    def test_no_approval(self):self.assertFalse(state.update(self.db,0,"hardened",False));self.assertEqual(state.read(self.db),(0,"baseline"))
    def test_update(self):self.assertTrue(state.update(self.db,0,"hardened",True));self.assertEqual(state.read(self.db),(1,"hardened"))
    def test_stale(self):state.update(self.db,0,"hardened",True);self.assertFalse(state.update(self.db,0,"baseline",True))
class Disponibilidad(unittest.TestCase):
    def test_error_budget(self):self.assertAlmostEqual(disponibilidad.downtime(43200,.999),43.2)
    def test_series(self):self.assertAlmostEqual(disponibilidad.series([.999,.999]),.998001)
    def test_parallel(self):self.assertAlmostEqual(disponibilidad.parallel([.99,.99]),.9999)
    def test_range(self):
        with self.assertRaises(ValueError):disponibilidad.series([1.1])
class Failover(unittest.TestCase):
    def test_choose(self):self.assertEqual(failover.demo()["replica"],"r2")
    def test_rpo(self):self.assertIsNone(failover.demo()["rpo_10"])
    def test_fence(self):self.assertIsNone(failover.demo()["sin_fence"])
    def test_verified(self):self.assertIsNone(failover.choose([{"id":"r","healthy":True,"lag":0,"fenced":True,"verified":False}],10))
class Continuidad(unittest.TestCase):
    def test_loss(self):self.assertEqual(continuidad.demo()["loss_min"],10)
    def test_duration(self):self.assertEqual(continuidad.demo()["restore_min"],55)
    def test_rpo(self):self.assertFalse(continuidad.assess(600,580,[10],15,60)["rpo_ok"])
    def test_rto(self):self.assertFalse(continuidad.assess(600,595,[61],15,60)["rto_ok"])
class Restore(unittest.TestCase):
    def test_integrity(self):self.assertTrue(restore.demo()["integridad"])
    def test_consistent(self):self.assertTrue(restore.demo()["coherente"])
    def test_point(self):self.assertTrue(restore.demo()["distinto_origen"])
    def test_bad_doc(self):self.assertFalse(restore.demo()["documento_alterado"])
class Presupuesto(unittest.TestCase):
    def test_sum(self):self.assertEqual(presupuesto.demo()["unidades"],50)
    def test_alert(self):self.assertEqual(presupuesto.alert(40,50),"ALERTA")
    def test_over(self):self.assertEqual(presupuesto.alert(50,50),"EXCEDIDO")
    def test_negative(self):
        with self.assertRaises(ValueError):presupuesto.estimate(-1,0,0,0,0)
class Incidente(unittest.TestCase):
    def test_scope(self):self.assertEqual(incidente.demo()["sin_autorizacion"],"ESCALAR")
    def test_evidence(self):self.assertEqual(incidente.demo()["preservar"],"PRESERVAR_EVIDENCIA")
    def test_retest(self):self.assertEqual(incidente.demo()["no_cerrar"],"RECUPERACION_PENDIENTE")
    def test_review(self):self.assertEqual(incidente.decide(True,True,True,True,True),"REVISAR_CIERRE")
class Gate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.d=gate.demo()
    def test_local(self):self.assertEqual(self.d["local"],31)
    def test_total(self):self.assertEqual(self.d["total"],57)
    def test_pending(self):self.assertEqual(self.d["gate"],"PENDIENTE")
    def test_real(self):self.assertEqual(self.d["checks"]["kms_actual"],"NO_EJECUTADO")
if __name__=="__main__":unittest.main()
