import sys, unittest, sqlite3, time, asyncio, secrets
from pathlib import Path
from dataclasses import replace
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"codigo"))
import identidad, passwords, cuotas, totp, recuperacion, passkey_modelo, sesion, stepup, pkce, codigo_oauth, scopes
import jwt_seguro, oidc, jwks, refresh, api_keys, politica, delegacion, idempotencia, webhook, rag_acl, rag_cache
import herramientas, aprobacion, auditoria, identidad_federada, bff, introspeccion, sender_modelo, provision, limites_agente, api_aula, integrador

class Identidad(unittest.TestCase):
    def test_contexto(self):self.assertEqual(identidad.contexto(identidad.A,"A"),identidad.A)
    def test_otro(self):self.assertIsNone(identidad.contexto(identidad.A,"B"))
    def test_baja(self):self.assertIsNone(identidad.contexto(identidad.baja(identidad.A),"A"))
    def test_version(self):self.assertEqual(identidad.baja(identidad.A).version,2)
    def test_servicio(self):self.assertEqual(identidad.BOT.tipo,"servicio")
class Password(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.r=passwords.alta("frase ficticia")
    def test_valida(self):self.assertTrue(passwords.verificar("frase ficticia",self.r))
    def test_distinta(self):self.assertFalse(passwords.verificar("otra",self.r))
    def test_parametros(self):self.assertFalse(passwords.verificar("frase ficticia",replace(self.r,N=2**15)))
    def test_limite(self):self.assertFalse(passwords.verificar("x"*1025,self.r))
    def test_sal(self):self.assertNotEqual(passwords.alta("frase ficticia").sal,self.r.sal)
    def test_longitud(self):self.assertEqual(len(self.r.digest),32)
class Cuotas(unittest.TestCase):
    def test_maximo(self):self.assertEqual(cuotas.demo()["A"],[True,True,True,False])
    def test_sujeto(self):self.assertTrue(cuotas.demo()["B"])
    def test_ventana(self):self.assertTrue(cuotas.demo()["nueva"])
class TOTP(unittest.TestCase):
    def test_vector_publico(self):self.assertEqual(totp.codigo(b"12345678901234567890",1),"287082")
    def test_replay(self):self.assertFalse(totp.demo()["replay"])
    def test_valido(self):self.assertTrue(totp.demo()["acepta"])
    def test_siguiente(self):self.assertTrue(totp.demo()["siguiente"])
    def test_formato(self):self.assertFalse(totp.Verificador().verificar("１２３４５６",60))
    def test_pasado(self):
        v=totp.Verificador();self.assertTrue(v.verificar(totp.codigo(v.semilla,10),300))
        self.assertFalse(v.verificar(totp.codigo(v.semilla,9),300))
class Recuperacion(unittest.TestCase):
    def test_unico(self):self.assertTrue(recuperacion.demo()["primero"])
    def test_repetido(self):self.assertFalse(recuperacion.demo()["repetido"])
    def test_desconocido(self):self.assertFalse(recuperacion.demo()["desconocido"])
    def test_digests(self):
        r=recuperacion.Recuperacion();raw=r.emitir();self.assertNotIn(raw,r.hashes)
class Passkey(unittest.TestCase):
    def test_origen(self):self.assertFalse(passkey_modelo.demo()["origen_distinto"])
    def test_firma(self):self.assertTrue(passkey_modelo.demo()["valida"])
    def test_replay(self):self.assertFalse(passkey_modelo.demo()["repetida"])
    def test_alterada(self):
        from cryptography.hazmat.primitives.asymmetric import ec
        v=passkey_modelo.Verificador(ec.generate_private_key(ec.SECP256R1()).public_key())
        self.assertFalse(v.verificar(v.reto,"https://portal.lab.test","lab.test","u1",b"no firma"))
class Sesion(unittest.TestCase):
    def test_antigua(self):self.assertIsNone(sesion.demo()["antiguo"])
    def test_nueva(self):self.assertEqual(sesion.demo()["nuevo"],"u1")
    def test_idle(self):self.assertIsNone(sesion.demo()["idle"])
    def test_revocada(self):
        s=sesion.Sesiones();x=s.crear("u1",0,1);s.revocar(x);self.assertIsNone(s.ver(x,1,1))
    def test_version(self):
        s=sesion.Sesiones();x=s.crear("u1",0,1);self.assertIsNone(s.ver(x,1,2))
    def test_absoluto_rotacion(self):
        s=sesion.Sesiones(absoluto=100,inactividad=60);x=s.crear("u1",0,1)
        y=s.renovar(x,50,1);self.assertEqual(s.ver(y,99,1),"u1");self.assertIsNone(s.ver(y,100,1))
    def test_inactivo(self):
        s=sesion.Sesiones();x=s.crear("u1",0,1);self.assertIsNone(s.ver(x,1,1,False))
    def test_regresion_reloj(self):
        s=sesion.Sesiones();x=s.crear("u1",10,1);self.assertIsNone(s.ver(x,9,1))
class StepUp(unittest.TestCase):
    def test_fresco(self):self.assertTrue(stepup.demo()["firma_fresca"])
    def test_antiguo(self):self.assertFalse(stepup.demo()["firma_antigua"])
    def test_leer(self):self.assertTrue(stepup.demo()["leer"])
    def test_version(self):self.assertFalse(stepup.demo()["baja"])
    def test_metodo(self):self.assertFalse(stepup.permitir(stepup.Contexto("u1",0,frozenset({"pwd"}),1),1,"firmar",1))
    def test_accion(self):self.assertFalse(stepup.permitir(stepup.Contexto("u1",0,frozenset(),1),1,"desconocida",1))
class PKCE(unittest.TestCase):
    def test_vector_publico(self):self.assertEqual(pkce.s256("dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk"),"E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM")
    def test_largo(self):self.assertEqual(pkce.demo()["challenge_len"],43)
    def test_verifier(self):self.assertTrue(pkce.demo()["verifier"])
    def test_otro(self):self.assertFalse(pkce.demo()["otro"])
    def test_state(self):self.assertFalse(pkce.demo()["estado"])
    def test_replay(self):self.assertFalse(pkce.demo()["replay"])
    def test_corto(self):
        with self.assertRaises(ValueError):pkce.s256("abc")
    def test_issuer(self):
        f=pkce.Flujo();self.assertFalse(f.callback(f.estado,"https://otro.lab.test",f.redirect))
    def test_redirect(self):
        f=pkce.Flujo();self.assertFalse(f.callback(f.estado,f.issuer,"https://otro.lab.test/retorno"))
class Codigo(unittest.TestCase):
    def test_cliente(self):self.assertFalse(codigo_oauth.demo()["cliente_erroneo"])
    def test_canje(self):self.assertTrue(codigo_oauth.demo()["canje"])
    def test_replay(self):self.assertFalse(codigo_oauth.demo()["replay"])
    def test_expira(self):
        f=pkce.Flujo();e=codigo_oauth.Emisor();c=e.emitir(f.cliente,f.redirect,f.challenge,0)
        self.assertFalse(e.canjear(c,f.cliente,f.redirect,f.verifier,60))
    def test_redirect(self):
        f=pkce.Flujo();e=codigo_oauth.Emisor();c=e.emitir(f.cliente,f.redirect,f.challenge,0)
        self.assertFalse(e.canjear(c,f.cliente,"https://otro.lab.test",f.verifier,1))
class Scopes(unittest.TestCase):
    def test_interseccion(self):self.assertEqual(scopes.demo()["concedidos"],["doc:read"])
    def test_escritura(self):self.assertFalse(scopes.demo()["editar"])
    def test_cliente(self):self.assertEqual(scopes.conceder("otro",{"doc:read"},{"doc:read"},{"doc:read"}),frozenset())
    def test_no_prefijo(self):self.assertFalse(scopes.permite({"doc:read"},"doc"))
class JWT(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.e=jwt_seguro.Emisor()
    def v(self,**claims):return jwt_seguro.validar(self.e.emitir(**claims),self.e.claves)
    def test_valido(self):self.assertIsNotNone(self.v())
    def test_aud(self):self.assertIsNone(self.v(aud="otro"))
    def test_iss(self):self.assertIsNone(self.v(iss="https://otro.lab.test"))
    def test_exp(self):self.assertIsNone(self.v(exp=int(time.time())-1))
    def test_nbf(self):self.assertIsNone(self.v(nbf=int(time.time())+60))
    def test_iat(self):self.assertIsNone(self.v(iat=int(time.time())+60))
    def test_ver(self):self.assertIsNone(self.v(ver=2))
    def test_tenant(self):self.assertIsNone(self.v(tenant="C"))
    def test_scope_tipo(self):self.assertIsNone(self.v(scope=["doc:read"]))
    def test_sub_vacio(self):self.assertIsNone(self.v(sub=""))
    def test_largo(self):self.assertIsNone(jwt_seguro.validar("x"*4097,self.e.claves))
    def test_claves(self):self.assertIsNone(jwt_seguro.validar(self.e.emitir(),{}))
    def test_firma_otro(self):self.assertIsNone(jwt_seguro.validar(jwt_seguro.Emisor().emitir(),self.e.claves))
    def test_max_vigencia(self):self.assertIsNone(self.v(exp=int(time.time())+1000))
    def test_id_token(self):self.assertIsNone(jwt_seguro.validar(oidc.emitir_id(self.e,"nonce"),self.e.claves))
class OIDC(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.e=jwt_seguro.Emisor()
    def v(self,**claims):return oidc.validar_id(oidc.emitir_id(self.e,"nonce",**claims),self.e.claves,"nonce")
    def test_valido(self):self.assertIsNotNone(self.v())
    def test_nonce(self):self.assertIsNone(oidc.validar_id(oidc.emitir_id(self.e,"uno"),self.e.claves,"dos"))
    def test_aud(self):self.assertIsNone(self.v(aud="otra"))
    def test_iss(self):self.assertIsNone(self.v(iss="https://otro.lab.test"))
    def test_exp(self):self.assertIsNone(self.v(exp=int(time.time())-1))
    def test_tipo(self):self.assertIsNone(oidc.validar_id(self.e.emitir(),self.e.claves,"nonce"))
    def test_auth_time(self):self.assertIsNone(self.v(auth_time=int(time.time())+60))
class JWKS(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.d=jwks.demo()
    def test_solapa(self):self.assertEqual(self.d["solapamiento"],[True,True])
    def test_retira(self):self.assertTrue(self.d["retirado"])
    def test_nuevo(self):self.assertTrue(self.d["nuevo"])
    def test_duplicado(self):
        e=jwt_seguro.Emisor();a=jwks.Anillo(e)
        with self.assertRaises(ValueError):a.agregar(e.kid,e.claves[e.kid])
class Refresh(unittest.TestCase):
    def setUp(self):self.db=sqlite3.connect(":memory:");self.r=refresh.Rotador(self.db);self.k=self.r.inicial("u1","portal",0)
    def tearDown(self):self.db.close()
    def test_rotar(self):self.assertEqual(self.r.rotar(self.k,"portal",1)[0],"ROTADO")
    def test_reuso(self):
        self.r.rotar(self.k,"portal",1);self.assertEqual(self.r.rotar(self.k,"portal",2)[0],"REUSO")
    def test_cascada(self):
        _,x=self.r.rotar(self.k,"portal",1);self.r.rotar(self.k,"portal",2);self.assertEqual(self.r.rotar(x,"portal",3),("INVALIDO",None))
    def test_cliente(self):self.assertEqual(self.r.rotar(self.k,"otro",1),("INVALIDO",None))
    def test_exp(self):self.assertEqual(self.r.rotar(self.k,"portal",300),("INVALIDO",None))
    def test_cliente_no_consume(self):
        self.r.rotar(self.k,"otro",1);self.assertEqual(self.r.rotar(self.k,"portal",1)[0],"ROTADO")
    def test_no_raw(self):self.assertNotIn(self.k,[x[0] for x in self.db.execute("SELECT digest FROM tokens")])
    def test_rollback(self):
        self.db.execute("CREATE TRIGGER bloquear BEFORE INSERT ON tokens BEGIN SELECT RAISE(ABORT, 'fixture'); END;")
        with self.assertRaises(sqlite3.IntegrityError):self.r.rotar(self.k,"portal",1)
        self.assertEqual(self.db.execute("SELECT usado FROM tokens").fetchone()[0],0)
class APIKey(unittest.TestCase):
    def test_valida(self):self.assertTrue(api_keys.demo()["valido"])
    def test_tenant(self):self.assertFalse(api_keys.demo()["otro_tenant"])
    def test_rol(self):self.assertFalse(api_keys.demo()["editar"])
    def test_revocada(self):self.assertFalse(api_keys.demo()["revocada"])
    def test_exp(self):
        r=api_keys.Registro();k=r.emitir("A",{"doc:read"},10);self.assertFalse(r.buscar(k,"A","doc:read",10))
class Politica(unittest.TestCase):
    def test_leer(self):self.assertTrue(politica.demo()["leer_A"])
    def test_otro(self):self.assertFalse(politica.demo()["otro"])
    def test_firmado(self):self.assertFalse(politica.demo()["firmado"])
    def test_scope(self):self.assertFalse(politica.demo()["scope"])
    def test_bot(self):self.assertFalse(politica.demo()["bot"])
    def test_relacion(self):
        s=identidad.Principal("u3","A",frozenset({"lector"}))
        self.assertTrue(politica.decidir(s,{"doc:read"},"doc:read",politica.DOCS[1]))
    def test_baja(self):self.assertFalse(politica.decidir(identidad.baja(identidad.A),{"doc:read"},"doc:read",politica.DOCS[1]))
    def test_matriz(self):
        u3=identidad.Principal("u3","A",frozenset({"lector"}))
        esperado={"u1":{(1,"doc:read"),(1,"doc:edit"),(3,"doc:read")},"u2":{(2,"doc:read")},"u3":{(1,"doc:read"),(3,"doc:read")},"s1":set()}
        for s in (identidad.A,identidad.B,u3,identidad.BOT):
            for i,d in politica.DOCS.items():
                for accion in ("doc:read","doc:edit"):
                    with self.subTest(s=s.sid,i=i,a=accion):
                        self.assertEqual(politica.decidir(s,{"doc:read","doc:edit"},accion,d),(i,accion) in esperado[s.sid])
class Delegacion(unittest.TestCase):
    def test_atenua(self):self.assertEqual(delegacion.demo()["scope"],["rag:read"])
    def test_exp(self):self.assertEqual(delegacion.demo()["exp"],100)
    def test_tenant(self):self.assertTrue(delegacion.demo()["otro_tenant"])
    def test_actor(self):self.assertEqual(delegacion.demo()["actor"],"retriever")
class Idempotencia(unittest.TestCase):
    def test_creado(self):self.assertEqual(idempotencia.demo()["primero"],("CREADO",1))
    def test_repetido(self):self.assertEqual(idempotencia.demo()["repetido"],("REPETIDO",1))
    def test_conflicto(self):self.assertEqual(idempotencia.demo()["conflicto"],("CONFLICTO",None))
    def test_efecto(self):self.assertEqual(idempotencia.demo()["efectos"],1)
    def test_tenants(self):
        r=idempotencia.Registro();r.ejecutar("A","u1","documento:crear","k",{});r.ejecutar("B","u1","documento:crear","k",{});self.assertEqual(r.efectos,2)
class Webhook(unittest.TestCase):
    def test_valido(self):self.assertTrue(webhook.demo()["valido"])
    def test_alterado(self):self.assertFalse(webhook.demo()["alterado"])
    def test_repetido(self):self.assertFalse(webhook.demo()["repetido"])
    def test_vencido(self):self.assertFalse(webhook.demo()["vencido"])
    def test_limite(self):
        r=webhook.Receptor();b=b"x"*1025;self.assertFalse(r.recibir("evt1",1,b,r.mac("evt1",1,b),1))
class RAG(unittest.TestCase):
    def test_A(self):self.assertEqual(rag_acl.demo()["A"],["a1"])
    def test_B(self):self.assertEqual(rag_acl.demo()["B"],["b1"])
    def test_otro(self):self.assertEqual(rag_acl.demo()["otro"],[])
    def test_version(self):self.assertEqual(rag_acl.demo()["vieja_version"],[])
    def test_limite(self):self.assertEqual(rag_acl.recuperar("u1","A","contrato",1,3),[])
    def test_matriz(self):
        for subj,t,version in __import__("itertools").product(("u1","u2","u3"),("A","B"),(1,2)):
            with self.subTest(subj=subj,t=t,v=version):
                e={("u1","A"):["a1"],("u3","A"):["a2"],("u2","B"):["b1"]}.get((subj,t),[]) if version==1 else []
                self.assertEqual([x["id"] for x in rag_acl.recuperar(subj,t,"contrato",version)],e)
class Cache(unittest.TestCase):
    def test_estable(self):self.assertTrue(rag_cache.demo()["estable"])
    def test_tenant(self):self.assertTrue(rag_cache.demo()["otro_tenant"])
    def test_sujeto(self):self.assertTrue(rag_cache.demo()["otro_sujeto"])
    def test_revoca(self):self.assertTrue(rag_cache.demo()["revocacion"])
class Herramienta(unittest.TestCase):
    def test_lectura(self):self.assertEqual(herramientas.demo()["lee"],"PERMITIDO_LECTURA")
    def test_otro(self):self.assertEqual(herramientas.demo()["otro"],"DENEGADO")
    def test_extra(self):self.assertEqual(herramientas.demo()["extra"],"ESQUEMA")
    def test_mutacion(self):self.assertEqual(herramientas.demo()["mutacion"],"HERRAMIENTA")
class Aprobacion(unittest.TestCase):
    def test_aceptada(self):self.assertTrue(aprobacion.demo()["aprobado"])
    def test_argumentos(self):self.assertFalse(aprobacion.demo()["argumentos"])
    def test_replay(self):self.assertFalse(aprobacion.demo()["repetido"])
    def test_autorizacion(self):
        a=aprobacion.Aprobacion("u1","A","leer",aprobacion.huella({}),1,10)
        self.assertFalse(a.consumir("u1","A","leer",{},1,1,False))
    def test_expira(self):
        a=aprobacion.Aprobacion("u1","A","leer",aprobacion.huella({}),1,10)
        self.assertFalse(a.consumir("u1","A","leer",{},1,10,True))
class Auditoria(unittest.TestCase):
    def test_proyeccion(self):self.assertEqual(set(auditoria.demo()["evento"]),{"accion","resultado","actor","tenant","correlacion","politica"})
    def test_accion(self):self.assertIsNone(auditoria.demo()["campo_no_confiable"])
    def test_actor(self):self.assertIsNone(auditoria.evento("leer","DENEGADO","otro","A",1,1))
class Federacion(unittest.TestCase):
    def test_emisor(self):self.assertEqual(identidad_federada.demo()["primero"],"u1")
    def test_emisor_diferente(self):self.assertEqual(identidad_federada.demo()["segundo"],"u2")
    def test_tenant(self):self.assertIsNone(identidad_federada.demo()["cruce"])
    def test_baja(self):self.assertIsNone(identidad_federada.demo()["baja"])
class BFF(unittest.TestCase):
    def test_positivo(self):self.assertTrue(bff.demo()["correcto"])
    def test_csrf(self):self.assertFalse(bff.demo()["sin_csrf"])
    def test_origen(self):self.assertFalse(bff.demo()["origen"])
    def test_version(self):self.assertFalse(bff.demo()["version"])
class Introspeccion(unittest.TestCase):
    def test_activo(self):self.assertTrue(introspeccion.demo()["valida"]["active"])
    def test_aud(self):self.assertFalse(introspeccion.demo()["otro"]["active"])
    def test_exp(self):self.assertFalse(introspeccion.demo()["expirada"]["active"])
    def test_auth(self):self.assertFalse(introspeccion.demo()["sin_auth"]["active"])
    def test_rev(self):self.assertEqual(introspeccion.introspectar(introspeccion.Ficha("portal-api","u1","portal",100,True),"portal-api",True,0),{"active":False})
class Sender(unittest.TestCase):
    def test_clave(self):self.assertFalse(sender_modelo.demo()["otra_clave"])
    def test_valida(self):self.assertTrue(sender_modelo.demo()["valida"])
    def test_replay(self):self.assertFalse(sender_modelo.demo()["replay"])
class Provision(unittest.TestCase):
    def test_inicial(self):self.assertTrue(provision.demo()["inicial"])
    def test_movimiento(self):self.assertFalse(provision.demo()["token_obsoleto"])
    def test_nuevo(self):self.assertTrue(provision.demo()["nuevo"])
    def test_baja(self):self.assertFalse(provision.demo()["baja"])
class Presupuesto(unittest.TestCase):
    def test_ok(self):self.assertTrue(limites_agente.demo()["ok"])
    def test_exceso(self):self.assertFalse(limites_agente.demo()["exceso"])
    def test_negativo(self):self.assertFalse(limites_agente.demo()["negativo"])
    def test_restante(self):self.assertEqual(limites_agente.demo()["restante"],[2,924,7])
class ASGI(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.d=api_aula.demo()
    def test_estados(self):self.assertEqual(self.d["estados"],[401,401,200,404,404,404,404,422,413,200,200,200,403,200,200,401])
    def test_intacto(self):self.assertTrue(self.d["intacto"])
    def test_A(self):self.assertEqual(self.d["A"],"Informe A")
    def test_B(self):self.assertEqual(self.d["B"],"Contrato B")
    def test_rag_A(self):self.assertEqual(self.d["rag_A"],["a1"])
    def test_rag_B(self):self.assertEqual(self.d["rag_B"],["b1"])
    def test_cache(self):self.assertEqual(self.d["cache"],"no-store")
    def test_eventos(self):self.assertEqual(self.d["eventos"],14)
class Integrador(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.r=integrador.demo()
    def test_locales(self):self.assertEqual(self.r["locales"],26)
    def test_total(self):self.assertEqual(self.r["total"],38)
    def test_gate(self):self.assertEqual(self.r["gate"],"PENDIENTE")
    def test_llm(self):self.assertEqual(self.r["controles"]["llm_real"],"NO_EJECUTADO")
