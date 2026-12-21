import sys,unittest,tempfile,copy,json,io,tarfile,gzip
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"codigo"))
import oci,capas,plataforma,namespaces,uidmap,cgroup,runtime,virtualizacion,red,puertos,volumen,secretos,health,contexto,dockerfile,cache,compose_modelo,sbom,vex,firma,procedencia,workflow,git_aula,rollout,backup,telemetria,egreso,sonda,gate
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
class OCI(unittest.TestCase):
    def test_reproducible(self):self.assertEqual(oci.build(),oci.build())
    def test_layout(self):self.assertTrue(oci.layout_demo()["layout"])
    def test_manifest(self):
        i,b=oci.build();self.assertEqual(oci.verify(i,b)["blobs"],3)
    def test_diff(self):
        i,b=oci.build();self.assertEqual(oci.verify(i,b)["diff_id"],oci.digest(oci.tar_bytes({"base.txt":b"artefacto de aula\n"})))
    def test_corrupt(self):
        i,b=oci.build();k=next(iter(b));b[k]=b[k]+b"x"
        with self.assertRaises(ValueError):oci.verify(i,b)
    def test_wrong_size(self):
        i,b=oci.build();d=json.loads(i);d["manifests"][0]["size"]+=1
        with self.assertRaises(ValueError):oci.verify(oci.serial(d),b)
    def test_wrong_platform(self):
        i,b=oci.build();d=json.loads(i);d["manifests"][0]["platform"]["architecture"]="arm64"
        with self.assertRaises(ValueError):oci.verify(oci.serial(d),b)
    def test_quota(self):
        with self.assertRaises(ValueError):oci.inflate(gzip.compress(b"x"*65537))
    def test_media(self):
        i,b=oci.build();d=json.loads(i);d["manifests"][0]["mediaType"]="wrong"
        with self.assertRaises(ValueError):oci.verify(oci.serial(d),b)
    def test_no_extra(self):
        i,b=oci.build();b["sha256:test"]=b"x"
        with self.assertRaises(ValueError):oci.verify(i,b)
class Capas(unittest.TestCase):
    def test_replace(self):self.assertEqual(capas.demo()["valor"],"v2")
    def test_whiteout(self):self.assertEqual(capas.demo()["estado"],["estado.txt"])
    def test_original_bytes(self):self.assertTrue(capas.demo()["bytes_en_capa_anterior"])
    def test_bad_whiteout(self):
        with self.assertRaises(ValueError):capas.apply([oci.tar_bytes({".wh.base.txt":b"x"})])
    def test_size(self):
        with self.assertRaises(ValueError):capas.apply([oci.tar_bytes({"base.txt":b"x"*129})])
    def test_closed_names(self):
        with self.assertRaises(ValueError):oci.tar_bytes({"other":b"x"})
class Plataforma(unittest.TestCase):
    def setUp(self):
        self.ds=[{"digest":"a","platform":{"os":"linux","architecture":"amd64"}},{"digest":"b","platform":{"os":"linux","architecture":"arm64","variant":"v8"}}]
    def test_amd(self):self.assertEqual(plataforma.choose(self.ds,"linux","amd64"),"a")
    def test_arm(self):self.assertEqual(plataforma.choose(self.ds,"linux","arm64","v8"),"b")
    def test_ambiguous(self):
        with self.assertRaises(ValueError):plataforma.choose(self.ds+[self.ds[0]],"linux","amd64")
    def test_absent(self):
        with self.assertRaises(ValueError):plataforma.choose(self.ds,"windows","amd64")
    def test_variant(self):
        with self.assertRaises(ValueError):plataforma.choose(self.ds,"linux","arm64")
class Namespaces(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.d=namespaces.demo()
    def test_types(self):self.assertEqual(len(self.d["tipos"]),7)
    def test_links(self):self.assertTrue(all(self.d["tipos"].values()))
    def test_uid(self):self.assertTrue(self.d["uid_propio_mapeado"])
    def test_lines(self):self.assertGreater(self.d["lineas_mapa"],0)
class UIDMap(unittest.TestCase):
    def test_root(self):self.assertEqual(uidmap.translate(0),100000)
    def test_app(self):self.assertEqual(uidmap.translate(10001),110001)
    def test_boundary(self):self.assertEqual(uidmap.translate(65535),165535)
    def test_outside(self):self.assertIsNone(uidmap.translate(65536))
    def test_overlap(self):self.assertIsNone(uidmap.translate(3,[(0,10,5),(2,20,5)]))
    def test_negative(self):
        with self.assertRaises(ValueError):uidmap.translate(-1)
class Cgroup(unittest.TestCase):
    def test_cpu(self):self.assertEqual(cgroup.cpu(150000,100000),1.5)
    def test_unlimited(self):self.assertIsNone(cgroup.cpu(None,100000))
    def test_period(self):
        with self.assertRaises(ValueError):cgroup.cpu(1,0)
    def test_pressure(self):self.assertEqual(cgroup.memory(900,800,1024),"PRESION")
    def test_over(self):self.assertEqual(cgroup.memory(1025,800,1024),"SOBRE_MAX")
    def test_boundary(self):self.assertEqual(cgroup.memory(800,800,1024),"DENTRO")
    def test_budget(self):self.assertEqual(cgroup.budget(4096,1024,[512,1024,1024]),512)
    def test_negative_budget(self):self.assertEqual(cgroup.budget(10,5,[6]),-1)
class Runtime(unittest.TestCase):
    def test_base(self):self.assertEqual(runtime.evaluate(runtime.BASE),[])
    def test_uid(self):self.assertIn("uid",runtime.evaluate(runtime.BASE|{"uid":0}))
    def test_privileged(self):self.assertIn("privileged",runtime.evaluate(runtime.BASE|{"privileged":True}))
    def test_nnp(self):self.assertIn("nnp",runtime.evaluate(runtime.BASE|{"nnp":False}))
    def test_cap(self):self.assertIn("caps",runtime.evaluate(runtime.BASE|{"capabilities":["unexpected"]}))
    def test_read(self):self.assertIn("readonly",runtime.evaluate(runtime.BASE|{"readonly":False}))
    def test_ns(self):self.assertIn("namespaces",runtime.evaluate(runtime.BASE|{"namespaces":[]}))
class Virtualizacion(unittest.TestCase):
    def test_vm(self):self.assertEqual(virtualizacion.decide(True,False,False,True),"VM")
    def test_kernel(self):self.assertEqual(virtualizacion.decide(False,True,False,True),"VM")
    def test_capacity(self):self.assertEqual(virtualizacion.decide(True,False,False,False),"REVISAR_CAPACIDAD")
    def test_devices(self):self.assertEqual(virtualizacion.decide(False,False,True,True),"REVISAR_DISPOSITIVOS")
    def test_container(self):self.assertEqual(virtualizacion.decide(False,False,False,True),"CONTENEDOR_EVALUAR")
class Red(unittest.TestCase):
    def test_api(self):self.assertTrue(red.allow("proxy","api",8080))
    def test_db(self):self.assertFalse(red.allow("proxy","db",5432))
    def test_app_db(self):self.assertTrue(red.allow("api","db",5432))
    def test_reverse(self):self.assertTrue(red.reach("db","api"));self.assertFalse(red.allow("db","api",8080))
    def test_matrix(self):
        for a in red.NETWORKS:
            for b in red.NETWORKS:
                for p in [8080,5432,9000,6333]:
                    with self.subTest(a=a,b=b,p=p):self.assertEqual(red.allow(a,b,p),(a,b,p) in red.ALLOW)
class Puertos(unittest.TestCase):
    d={"host_ip":"127.0.0.1","published":8443,"target":8080,"protocol":"tcp"}
    def test_loopback(self):self.assertEqual(puertos.exposure(self.d),"LOOPBACK")
    def test_v6_loopback(self):self.assertEqual(puertos.exposure(self.d|{"host_ip":"::1"}),"LOOPBACK")
    def test_v4(self):self.assertEqual(puertos.exposure(self.d|{"host_ip":"0.0.0.0"}),"TODAS_INTERFACES")
    def test_v6(self):self.assertEqual(puertos.exposure(self.d|{"host_ip":"::"}),"TODAS_INTERFACES")
    def test_invalid(self):self.assertEqual(puertos.exposure(self.d|{"published":0}),"REVISAR")
    def test_missing(self):self.assertEqual(puertos.exposure({"published":80}),"REVISAR")
class Volumen(unittest.TestCase):
    def test_read(self):self.assertTrue(volumen.decide("api","volume","docs","ro"))
    def test_write(self):self.assertFalse(volumen.decide("api","volume","docs","rw"))
    def test_worker(self):self.assertTrue(volumen.decide("worker","volume","docs","rw"))
    def test_bind(self):self.assertFalse(volumen.decide("api","bind","host","ro"))
    def test_other(self):self.assertFalse(volumen.decide("worker","volume","pgdata","rw"))
class Secretos(unittest.TestCase):
    def test_valid(self):self.assertTrue(secretos.authorize("api","firma-db","v2"))
    def test_old(self):self.assertFalse(secretos.authorize("api","firma-db","v1"))
    def test_cross(self):self.assertFalse(secretos.authorize("worker","firma-db","v2"))
    def test_none(self):self.assertFalse(secretos.authorize("unknown","no",None))
class Health(unittest.TestCase):
    def test_one(self):self.assertEqual(health.sequence([False]),["starting"])
    def test_recovery(self):self.assertEqual(health.demo()["estados"][-1],"healthy")
    def test_retries(self):self.assertEqual(health.sequence([True,False,False,False])[-1],"unhealthy")
    def test_reset(self):self.assertEqual(health.sequence([True,False,True,False,False])[-1],"healthy")
    def test_bad(self):
        with self.assertRaises(ValueError):health.sequence([True],0)
class Contexto(unittest.TestCase):
    def test_excluded(self):self.assertTrue(contexto.demo()["excluido"])
    def test_names(self):self.assertEqual(contexto.demo()["nombres"],["app.py","requirements.lock"])
    def test_missing(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):contexto.manifest(Path(d))
    def test_link(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/"requirements.lock").write_text("a");(p/"app.py").symlink_to("requirements.lock")
            with self.assertRaises(ValueError):contexto.manifest(p)
    def test_large(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/"requirements.lock").write_text("a");(p/"app.py").write_text("a"*1025)
            with self.assertRaises(ValueError):contexto.manifest(p)
class Dockerfile(unittest.TestCase):
    def test_profile(self):self.assertEqual(dockerfile.check(dockerfile.TEXT),[])
    def test_tag(self):self.assertIn("base",dockerfile.check(dockerfile.TEXT.replace(dockerfile.BASE,"base:latest")))
    def test_root(self):self.assertIn("usuario",dockerfile.check(dockerfile.TEXT.replace("10001:10001","0")))
    def test_unknown(self):self.assertIn("fuera_perfil",dockerfile.check(dockerfile.TEXT+"RUN fixture\n"))
    def test_missing_copy(self):self.assertIn("orden_o_ausencia",dockerfile.check(dockerfile.TEXT.replace("COPY app.py /app/app.py\n","")))
class Cache(unittest.TestCase):
    def test_same(self):self.assertTrue(cache.demo()["igual"])
    def test_code(self):self.assertTrue(cache.demo()["cambio_codigo"])
    def test_arch(self):self.assertTrue(cache.demo()["otra_plataforma"])
    def test_parent(self):self.assertNotEqual(cache.key("a","COPY",{},"p"),cache.key("b","COPY",{},"p"))
    def test_canonical(self):self.assertEqual(cache.key("a","COPY",{"a":1,"b":2},"p"),cache.key("a","COPY",{"b":2,"a":1},"p"))
class Compose(unittest.TestCase):
    def test_good(self):self.assertEqual(compose_modelo.check(compose_modelo.GOOD),[])
    def test_priv(self):self.assertIn("privileged",compose_modelo.demo()["privileged"])
    def test_duplicate(self):
        with self.assertRaises(ValueError):compose_modelo.parse("a: 1\na: 2")
    def test_anchor(self):
        with self.assertRaises(ValueError):compose_modelo.parse("a: &a 1\nb: *a")
    def test_interpolation(self):
        with self.assertRaises(ValueError):compose_modelo.parse("a: ${VAR}")
    def test_tag(self):
        with self.assertRaises(ValueError):compose_modelo.parse("a: !!str 1")
    def test_root(self):self.assertIn("user",compose_modelo.check(compose_modelo.GOOD.replace("10001:10001","0:0")))
    def test_cap(self):self.assertIn("cap_drop",compose_modelo.check(compose_modelo.GOOD.replace("[ALL]","[]")))
    def test_unknown(self):self.assertIn("ports",compose_modelo.check(compose_modelo.GOOD.replace("read_only: true","read_only: true\n    ports: []")))
class SBOM(unittest.TestCase):
    def test_delta(self):self.assertEqual(sbom.demo()["cambiados"],["api"])
    def test_added(self):self.assertEqual(sbom.demo()["agregados"],["json"])
    def test_duplicate(self):
        with self.assertRaises(ValueError):sbom.validate([{"bom-ref":"a","version":"1"}]*2,[])
    def test_missing_version(self):
        with self.assertRaises(ValueError):sbom.validate([{"bom-ref":"a"}],[])
    def test_dangling(self):
        with self.assertRaises(ValueError):sbom.validate([{"bom-ref":"a","version":"1"}],[("a","b")])
class VEX(unittest.TestCase):
    f={"artifact":"aula","component":"lib","id":"LAB-22","severity":"high"}
    def setUp(self):self.v=self.f|{"status":"not_affected","evidence":"contrato","approved":True,"expires":20}
    def test_missing(self):self.assertEqual(vex.decide(self.f,None,1),"BLOQUEAR")
    def test_valid(self):self.assertEqual(vex.decide(self.f,self.v,1),"EXCEPCION_REVISADA")
    def test_expired(self):self.assertEqual(vex.decide(self.f,self.v,20),"BLOQUEAR")
    def test_digest(self):self.assertEqual(vex.decide(self.f,self.v|{"artifact":"otro"},1),"BLOQUEAR")
    def test_approval(self):self.assertEqual(vex.decide(self.f,self.v|{"approved":False},1),"BLOQUEAR")
    def test_evidence(self):self.assertEqual(vex.decide(self.f,self.v|{"evidence":""},1),"BLOQUEAR")
class Firma(unittest.TestCase):
    def setUp(self):
        self.k=Ed25519PrivateKey.generate();self.pub=self.k.public_key();self.d=oci.digest(b"a");self.st={"subject":self.d,"builder":"aula"};self.sig=self.k.sign(oci.serial(self.st))
    def test_valid(self):self.assertTrue(firma.verify(self.pub,self.st,self.sig,self.d,"aula"))
    def test_other_digest(self):self.assertFalse(firma.verify(self.pub,self.st,self.sig,oci.digest(b"b"),"aula"))
    def test_wrong_builder(self):self.assertFalse(firma.verify(self.pub,self.st,self.sig,self.d,"otro"))
    def test_modified(self):self.assertFalse(firma.verify(self.pub,self.st|{"extra":"b"},self.sig,self.d,"aula"))
    def test_wrong_key(self):self.assertFalse(firma.verify(Ed25519PrivateKey.generate().public_key(),self.st,self.sig,self.d,"aula"))
    def test_length(self):self.assertEqual(len(self.sig),64)
class Procedencia(unittest.TestCase):
    def test_ok(self):self.assertTrue(procedencia.demo()["contrato"])
    def test_builder(self):self.assertFalse(procedencia.demo()["otro_builder"])
    def test_source(self):self.assertFalse(procedencia.demo()["otro_commit"])
    def test_missing(self):self.assertFalse(procedencia.check({},"a","b"))
class Workflow(unittest.TestCase):
    j={"event":"pull_request","permissions":{"contents":"read"},"runner":"ephemeral","secrets":[],"uses":["aula/action@"+"a"*40]}
    def test_ok(self):self.assertEqual(workflow.check(self.j),[])
    def test_ref(self):self.assertIn("pin",workflow.check(self.j|{"uses":["aula/action@main"]}))
    def test_privilege(self):self.assertIn("permisos",workflow.check(self.j|{"permissions":{"contents":"write"}}))
    def test_trigger(self):self.assertIn("evento",workflow.check(self.j|{"event":"pull_request_target"}))
    def test_runner(self):self.assertIn("runner",workflow.check(self.j|{"runner":"persistent"}))
    def test_secret(self):self.assertIn("secretos",workflow.check(self.j|{"secrets":["fixture-id"]}))
class Git(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.d=git_aula.demo()
    def test_sha(self):self.assertTrue(self.d["sha_40"])
    def test_change(self):self.assertTrue(self.d["cambio"])
    def test_parent(self):self.assertTrue(self.d["padre"])
    def test_clean(self):self.assertTrue(self.d["limpio"])
class Rollout(unittest.TestCase):
    def setUp(self):self.db=rollout.setup()
    def tearDown(self):self.db.close()
    def test_initial(self):self.assertEqual(rollout.row(self.db),(rollout.A,0))
    def test_rollback(self):self.assertFalse(rollout.promote(self.db,rollout.A,rollout.B,0,False));self.assertEqual(rollout.row(self.db),(rollout.A,0))
    def test_promote(self):self.assertTrue(rollout.promote(self.db,rollout.A,rollout.B,0,True));self.assertEqual(rollout.row(self.db),(rollout.B,1))
    def test_stale(self):rollout.promote(self.db,rollout.A,rollout.B,0,True);self.assertFalse(rollout.promote(self.db,rollout.A,rollout.B,0,True))
    def test_other_digest(self):self.assertFalse(rollout.promote(self.db,rollout.A,oci.digest(b"other"),0,True))
    def test_revision(self):self.assertFalse(rollout.promote(self.db,rollout.A,rollout.B,1,True))
class Backup(unittest.TestCase):
    def test_roundtrip(self):self.assertTrue(backup.demo()["restore"])
    def test_hashes(self):self.assertTrue(backup.demo()["hashes"])
    def test_no_overwrite(self):self.assertTrue(backup.demo()["segunda_rechazada"])
    def test_bad_data(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);self.assertFalse(backup.restore(oci.tar_bytes({"base.txt":b"wrong","estado.txt":b"docs-fixture"}),p));self.assertEqual(list(p.iterdir()),[])
    def test_missing(self):
        with tempfile.TemporaryDirectory() as d:self.assertFalse(backup.restore(oci.tar_bytes({"base.txt":b"db-fixture"}),Path(d)))
    def test_link(self):
        b=io.BytesIO()
        with tarfile.open(fileobj=b,mode="w") as t:
            m=tarfile.TarInfo("base.txt");m.type=tarfile.SYMTYPE;m.linkname="estado.txt";t.addfile(m)
        with tempfile.TemporaryDirectory() as d:self.assertFalse(backup.restore(b.getvalue(),Path(d)))
class Telemetria(unittest.TestCase):
    def test_count(self):self.assertEqual(telemetria.demo()["eventos"],2)
    def test_error(self):self.assertEqual(telemetria.demo()["errores"],1)
    def test_no_msg(self):self.assertTrue(telemetria.demo()["contenido_omitido"])
    def test_bad_time(self):self.assertEqual(telemetria.project([{"release":"d1","service":"api","status":"ok","ts":-1}],"d1"),[])
class Egreso(unittest.TestCase):
    def test_api(self):self.assertTrue(egreso.check("api","proveedor-modelo",443))
    def test_db(self):self.assertFalse(egreso.check("db","proveedor-modelo",443))
    def test_other(self):self.assertFalse(egreso.check("api","otro",443))
    def test_port(self):self.assertFalse(egreso.check("api","proveedor-modelo",80))
class Sonda(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.d=sonda.demo()
    def test_static(self):self.assertTrue(self.d["sin_interp"])
    def test_uid(self):self.assertTrue(self.d["no_root"])
    def test_observed(self):self.assertTrue(self.d["nnp_observado"] and self.d["root_ro_observado"])
    def test_not_docker(self):self.assertFalse(self.d["docker"])
class Gate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.d=gate.demo()
    def test_local(self):self.assertEqual(self.d["local"],28)
    def test_total(self):self.assertEqual(self.d["total"],51)
    def test_pending(self):self.assertEqual(self.d["gate"],"PENDIENTE")
    def test_runtime(self):self.assertEqual(self.d["checks"]["runtime_oci"],"NO_EJECUTADO")
    def test_no_fail(self):self.assertNotIn("FALLA",self.d["checks"].values())
if __name__=="__main__":unittest.main()
