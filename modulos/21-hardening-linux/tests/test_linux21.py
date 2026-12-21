import sys,unittest,tempfile,subprocess,os,io,tarfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"codigo"))
import modos,dac,acl,umask_aula,rutas_seguras,reemplazo,bloqueo,proc_propio,capacidades,no_new_privs,limites
import montajes,sysctl_modelo,pam_modelo,cuentas,ssh_claves,ssh_cliente,ssh_politica,sudo_politica,unidad,unidad_politica
import reinicios,cgroups_modelo,temporizador,red_modelo,apparmor_modelo,versiones,parches,journal,audit_modelo,integridad,respaldo,baseline,despliegue,timeline,integrador,verificar_unidad
class Modos(unittest.TestCase):
    def test_antes(self):self.assertEqual(modos.demo()["antes"],"0640")
    def test_despues(self):self.assertEqual(modos.demo()["despues"],"0600")
    def test_dueno(self):self.assertTrue(modos.demo()["propio"])
    def test_bytes(self):self.assertEqual(modos.demo()["bytes"],5)
    def test_bits(self):self.assertEqual(modos.bits(0o100600),"0600")
class DAC(unittest.TestCase):
    def test_dueno(self):self.assertTrue(dac.demo()["dueno_w"])
    def test_grupo(self):self.assertTrue(dac.demo()["grupo_r"])
    def test_no_escritura(self):self.assertFalse(dac.demo()["grupo_w"])
    def test_otro(self):self.assertFalse(dac.demo()["otro_r"])
    def test_no_fallback(self):self.assertFalse(dac.permitir(0o046,10,20,10,{20},"r"))
    def test_root_no_modelado(self):self.assertFalse(dac.permitir(0o777,10,20,0,{20},"r"))
    def test_matriz(self):
        for mode in (0o600,0o640,0o750,0o004):
            for uid,groups,shift in ((10,{20},6),(11,{20},3),(12,{30},0)):
                for op,bit in (("r",4),("w",2),("x",1)):
                    with self.subTest(m=oct(mode),uid=uid,op=op):
                        self.assertEqual(dac.permitir(mode,10,20,uid,groups,op),bool((mode>>shift)&bit))
class ACL(unittest.TestCase):
    def test_dueno(self):self.assertTrue(acl.demo()["dueno_w"])
    def test_nom_r(self):self.assertTrue(acl.demo()["nombrado_r"])
    def test_nom_w(self):self.assertFalse(acl.demo()["nombrado_w"])
    def test_grupo_w(self):self.assertFalse(acl.demo()["grupo_w"])
    def test_ajeno(self):self.assertFalse(acl.demo()["ajeno_r"])
    def test_nom_prevalece(self):self.assertFalse(acl.acceso(10,6,11,{11:0},[4],7,4,4))
    def test_union(self):self.assertTrue(acl.acceso(10,6,12,{},[2,4],6,0,2))
class Umask(unittest.TestCase):
    def test_archivo(self):self.assertEqual(umask_aula.demo()["archivo"],"0600")
    def test_directorio(self):self.assertEqual(umask_aula.demo()["directorio"],"0700")
class Rutas(unittest.TestCase):
    def test_regular(self):self.assertEqual(rutas_seguras.demo()["regular"],"fixture")
    def test_symlink(self):self.assertIsNone(rutas_seguras.demo()["symlink"])
    def test_directorio(self):self.assertIsNone(rutas_seguras.demo()["directorio"])
    def test_fuera(self):self.assertIsNone(rutas_seguras.demo()["fuera"])
    def test_limite(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"dato.txt";p.write_bytes(b"x"*65)
            self.assertIsNone(rutas_seguras.leer(Path(d),"dato.txt"))
class Reemplazo(unittest.TestCase):
    def test_aborto(self):self.assertFalse(reemplazo.demo()["aborto"])
    def test_intacto(self):self.assertTrue(reemplazo.demo()["intacto"])
    def test_publicado(self):self.assertTrue(reemplazo.demo()["publicado"])
    def test_contenido(self):self.assertEqual(reemplazo.demo()["contenido"],"nuevo")
    def test_hash(self):self.assertTrue(reemplazo.demo()["sha256_ok"])
    def test_temporal(self):self.assertEqual(reemplazo.demo()["temporales"],0)
class Bloqueo(unittest.TestCase):
    def test_conflicto(self):self.assertTrue(bloqueo.demo()["conflicto"])
    def test_despues(self):self.assertTrue(bloqueo.demo()["despues"])
class Proc(unittest.TestCase):
    def test_uid(self):self.assertEqual(proc_propio.demo()["uid_campos"],4)
    def test_gid(self):self.assertEqual(proc_propio.demo()["gid_campos"],4)
    def test_cap(self):self.assertTrue(proc_propio.demo()["cap_eff_hex"])
    def test_nnp(self):self.assertTrue(proc_propio.demo()["nnp_valido"])
    def test_seccomp(self):self.assertTrue(proc_propio.demo()["seccomp_valido"])
    def test_proyeccion(self):self.assertEqual(proc_propio.recortar("Uid: 1 1 1 1\nName:fixture\n"),{"Uid":"1 1 1 1"})
class Capacidades(unittest.TestCase):
    def test_minimo(self):self.assertTrue(capacidades.demo()["perfil_minimo"])
    def test_nombres(self):self.assertEqual(capacidades.demo()["nombres"],["NET_BIND_SERVICE"])
    def test_excesivo(self):self.assertFalse(capacidades.demo()["excesivo"])
    def test_ptrace(self):self.assertFalse(capacidades.evaluar((1<<10)|(1<<19)))
    def test_vacio(self):self.assertFalse(capacidades.evaluar(0))
    def test_negativo(self):
        with self.assertRaises(ValueError):capacidades.nombres(-1)
class NNP(unittest.TestCase):
    def test_pr_get(self):self.assertEqual(no_new_privs.demo()["pr_get"],1)
    def test_proc(self):self.assertTrue(no_new_privs.demo()["proc"])
class Limites(unittest.TestCase):
    def test_acotado(self):self.assertTrue(limites.demo()["limite_acotado"])
    def test_hard(self):self.assertTrue(limites.demo()["hard_igual"])
    def test_aplicado(self):self.assertTrue(limites.demo()["aplicado"])
class Montajes(unittest.TestCase):
    def test_tmp(self):self.assertTrue(montajes.demo()["tmp"])
    def test_falta(self):self.assertFalse(montajes.demo()["falta"])
    def test_datos(self):self.assertTrue(montajes.demo()["datos"])
    def test_otro(self):self.assertFalse(montajes.demo()["desconocido"])
    def test_completo(self):self.assertEqual(montajes.opciones("rw,nodev"),frozenset({"rw","nodev"}))
class Sysctl(unittest.TestCase):
    def test_symlinks(self):self.assertEqual(sysctl_modelo.demo()["fs.protected_symlinks"],"COINCIDE")
    def test_hardlinks(self):self.assertEqual(sysctl_modelo.demo()["fs.protected_hardlinks"],"COINCIDE")
    def test_forward(self):self.assertEqual(sysctl_modelo.demo()["net.ipv4.ip_forward"],"REVISAR")
    def test_ausente(self):self.assertEqual(sysctl_modelo.demo()["kernel.yama.ptrace_scope"],"PENDIENTE")
class PAM(unittest.TestCase):
    def test_valido(self):self.assertTrue(pam_modelo.demo()["valido"])
    def test_required(self):self.assertFalse(pam_modelo.demo()["fallo_prev"])
    def test_requisite(self):self.assertFalse(pam_modelo.demo()["requisite"])
    def test_custom(self):self.assertFalse(pam_modelo.demo()["desconocido"])
    def test_suficiente(self):self.assertTrue(pam_modelo.pila([("sufficient",True)]))
    def test_vacia(self):self.assertFalse(pam_modelo.pila([]))
class Cuentas(unittest.TestCase):
    def test_servicio(self):self.assertEqual(cuentas.demo()["servicio"],[])
    def test_sin_dueno(self):self.assertIn("SIN_DUENO",cuentas.demo()["cuenta"])
    def test_login(self):self.assertIn("LOGIN_INTERACTIVO",cuentas.demo()["cuenta"])
    def test_baja(self):self.assertIn("BAJA_INCOMPLETA",cuentas.demo()["cuenta"])
class SSHClaves(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.r=ssh_claves.demo()
    def test_tipo(self):self.assertEqual(self.r["tipo"],"ED25519")
    def test_bits(self):self.assertEqual(self.r["bits"],256)
    def test_fingerprint(self):self.assertTrue(self.r["fingerprint_sha256"])
    def test_modo(self):self.assertTrue(self.r["privada_restringida"])
    def test_publica(self):self.assertTrue(self.r["publica"])
class SSHCliente(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.r=ssh_cliente.demo()
    def test_host(self):self.assertEqual(self.r["hostname"],"host-aula.invalid")
    def test_usuario(self):self.assertEqual(self.r["user"],"fixture")
    def test_port(self):self.assertEqual(self.r["port"],"22")
    def test_batch(self):self.assertEqual(self.r["batchmode"],"yes")
    def test_identities(self):self.assertEqual(self.r["identitiesonly"],"yes")
    def test_hostkey(self):self.assertIn(self.r["stricthostkeychecking"],("yes","true"))
    def test_forward(self):self.assertEqual(self.r["forwardagent"],"no")
class SSHPolitica(unittest.TestCase):
    def test_root(self):self.assertEqual(ssh_politica.demo()["permitrootlogin"],"COINCIDE")
    def test_password(self):self.assertEqual(ssh_politica.demo()["passwordauthentication"],"REVISAR")
    def test_pub(self):self.assertEqual(ssh_politica.demo()["pubkeyauthentication"],"COINCIDE")
    def test_ausente(self):self.assertEqual(ssh_politica.demo()["allowagentforwarding"],"PENDIENTE")
class Sudo(unittest.TestCase):
    def test_lector(self):self.assertTrue(sudo_politica.demo()["estado"])
    def test_lector_reinicio(self):self.assertFalse(sudo_politica.demo()["lector_reinicio"])
    def test_no_aprobacion(self):self.assertFalse(sudo_politica.demo()["sin_aprobacion"])
    def test_aprobado(self):self.assertTrue(sudo_politica.demo()["aprobado"])
    def test_otro(self):self.assertFalse(sudo_politica.demo()["otro"])
    def test_matriz(self):
        for rol in ("lector","operador","otro"):
            for accion in ("estado","reinicio_aprobado","otra"):
                for servicio in ("api-aula","db-aula"):
                    for aprobado in (True,False):
                        with self.subTest(rol=rol,a=accion,s=servicio,ok=aprobado):
                            e=servicio=="api-aula" and ((accion=="estado" and rol in {"lector","operador"}) or (accion=="reinicio_aprobado" and rol=="operador" and aprobado))
                            self.assertEqual(sudo_politica.permite(rol,accion,servicio,aprobado),e)
class Unidad(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.d=unidad.demo();cls.v=verificar_unidad.demo()
    def test_sintaxis(self):self.assertTrue(self.d["sintaxis_aceptada"])
    def test_no_inicio(self):self.assertFalse(self.d["iniciado"])
    def test_valida(self):self.assertTrue(self.v["valida"])
    def test_incompleta(self):self.assertFalse(self.v["sin_exec"])
    def test_no_inicio_verify(self):self.assertFalse(self.v["iniciado"])
class UnidadPolitica(unittest.TestCase):
    def test_user(self):self.assertEqual(unidad_politica.demo()["User"],"COINCIDE")
    def test_nnp(self):self.assertEqual(unidad_politica.demo()["NoNewPrivileges"],"COINCIDE")
    def test_cap(self):self.assertEqual(unidad_politica.demo()["CapabilityBoundingSet"],"COINCIDE")
    def test_umask(self):self.assertEqual(unidad_politica.demo()["UMask"],"REVISAR")
    def test_ausente(self):self.assertEqual(unidad_politica.evaluar({})["PrivateTmp"],"PENDIENTE")
class Reinicios(unittest.TestCase):
    def test_decisiones(self):self.assertEqual(reinicios.demo()["decisiones"],[True,True,True,False,True])
    def test_reloj(self):
        l=reinicios.Limite();self.assertTrue(l.aceptar(10));self.assertFalse(l.aceptar(9))
    def test_frontera(self):
        l=reinicios.Limite(60,1);self.assertTrue(l.aceptar(0));self.assertFalse(l.aceptar(59));self.assertTrue(l.aceptar(60))
class Cgroups(unittest.TestCase):
    def test_ok(self):self.assertTrue(cgroups_modelo.demo()["ok"])
    def test_exceso(self):self.assertFalse(cgroups_modelo.demo()["exceso"])
    def test_negativo(self):self.assertFalse(cgroups_modelo.demo()["negativo"])
    def test_saldo(self):self.assertEqual(cgroups_modelo.demo()["saldo"],[156,6,70])
    def test_pids(self):self.assertFalse(cgroups_modelo.Limite().reservar(1,9,1))
class Temporizador(unittest.TestCase):
    def test_primera(self):self.assertTrue(temporizador.demo()["primera"])
    def test_solapada(self):self.assertFalse(temporizador.demo()["solapada"])
    def test_fin(self):self.assertTrue(temporizador.demo()["fin"])
    def test_duplicada(self):self.assertFalse(temporizador.demo()["duplicada"])
    def test_siguiente(self):self.assertTrue(temporizador.demo()["siguiente"])
class Red(unittest.TestCase):
    def test_admin(self):self.assertTrue(red_modelo.demo()["admin"])
    def test_ssh_publico(self):self.assertFalse(red_modelo.demo()["publico_ssh"])
    def test_https(self):self.assertTrue(red_modelo.demo()["https"])
    def test_db_publica(self):self.assertFalse(red_modelo.demo()["db_publica"])
    def test_api_db(self):self.assertTrue(red_modelo.demo()["api_db"])
    def test_matriz(self):
        expected={("vpn-admin","ssh",22),("publico","proxy",443),("proxy","api",8000),("api","db",5432)}
        for a in ("vpn-admin","publico","proxy","api"):
            for b in ("ssh","proxy","api","db"):
                for port in (22,443,8000,5432):
                    with self.subTest(a=a,b=b,p=port):self.assertEqual(red_modelo.permitido(a,b,port),(a,b,port) in expected)
class AppArmor(unittest.TestCase):
    def test_entrada(self):self.assertTrue(apparmor_modelo.demo()["leer"])
    def test_escritura(self):self.assertFalse(apparmor_modelo.demo()["escribir_entrada"])
    def test_secreto(self):self.assertFalse(apparmor_modelo.demo()["secretos"])
    def test_resultado(self):self.assertTrue(apparmor_modelo.demo()["resultado"])
class Versiones(unittest.TestCase):
    def test_epoch(self):self.assertTrue(versiones.demo()["epoch"])
    def test_rc(self):self.assertFalse(versiones.demo()["rc"])
    def test_revision(self):self.assertTrue(versiones.demo()["revision"])
    def test_igual(self):self.assertTrue(versiones.demo()["igual"])
    def test_fuera(self):
        with self.assertRaises(ValueError):versiones.ge("fuera","1.0")
class Parches(unittest.TestCase):
    def test_aviso(self):self.assertEqual(parches.demo()["sin_aviso"],"PENDIENTE")
    def test_faltante(self):self.assertEqual(parches.demo()["faltante"],"APLICAR_EN_VENTANA")
    def test_reinicio(self):self.assertEqual(parches.demo()["reinicio"],"REINICIO_PENDIENTE")
    def test_retest(self):self.assertEqual(parches.demo()["retest"],"RETEST_PENDIENTE")
    def test_cerrado(self):self.assertEqual(parches.demo()["cerrado"],"VERIFICADO_LOCAL")
class Journal(unittest.TestCase):
    def test_eventos(self):self.assertEqual(len(journal.demo()["eventos"]),2)
    def test_errores(self):self.assertEqual(journal.demo()["errores"],1)
    def test_mensaje(self):self.assertFalse(journal.demo()["mensaje_incluido"])
    def test_invalido(self):self.assertEqual(journal.resumen([{"_SYSTEMD_UNIT":"api-aula.service","PRIORITY":"8","__REALTIME_TIMESTAMP":"1"}]),[])
    def test_otro(self):self.assertEqual(journal.resumen([{"_SYSTEMD_UNIT":"otro.service","PRIORITY":"3","__REALTIME_TIMESTAMP":"1"}]),[])
class Audit(unittest.TestCase):
    def test_grupo(self):self.assertEqual(audit_modelo.demo()["a1"],["PATH","SYSCALL"])
    def test_ignora(self):self.assertEqual(audit_modelo.demo()["a2"],["SYSCALL"])
    def test_esquema(self):self.assertEqual(audit_modelo.agrupar([{"id":"z","tipo":"PATH","resultado":"x","extra":"no"}]),{})
class Integridad(unittest.TestCase):
    def test_digest(self):self.assertTrue(integridad.demo()["digests_64"])
    def test_cambio(self):self.assertTrue(integridad.demo()["cambio_detectado"])
    def test_reproducible(self):self.assertTrue(integridad.demo()["reproducible"])
class Respaldo(unittest.TestCase):
    def test_restaurar(self):self.assertTrue(respaldo.demo()["restore"])
    def test_hash(self):self.assertTrue(respaldo.demo()["sha256"])
    def test_archivos(self):self.assertEqual(respaldo.demo()["archivos"],2)
    def test_invalido(self):
        with tempfile.TemporaryDirectory() as d:self.assertFalse(respaldo.restaurar(b"no tar",d))
    def test_limite(self):
        with tempfile.TemporaryDirectory() as d:self.assertFalse(respaldo.restaurar(b"x"*20481,d))
    def test_miembro_no_permitido(self):
        b=io.BytesIO()
        with tarfile.open(fileobj=b,mode="w") as t:
            i=tarfile.TarInfo("otro.txt");i.size=1;t.addfile(i,io.BytesIO(b"x"))
        with tempfile.TemporaryDirectory() as d:
            self.assertFalse(respaldo.restaurar(b.getvalue(),d));self.assertEqual(list(Path(d).iterdir()),[])
class Baseline(unittest.TestCase):
    def test_coincide(self):self.assertEqual(baseline.demo()["ssh_root"],"COINCIDE")
    def test_revisar(self):self.assertEqual(baseline.demo()["ssh_password"],"REVISAR")
    def test_ausente(self):self.assertEqual(baseline.demo()["audit"],"NO_OBSERVADO")
    def test_vacio(self):self.assertEqual(set(baseline.comparar({}).values()),{"NO_OBSERVADO"})
class Despliegue(unittest.TestCase):
    def test_consola(self):self.assertEqual(despliegue.demo()["sin_consola"],"BLOQUEADO")
    def test_retest(self):self.assertEqual(despliegue.demo()["sin_retest"],"REVERTIR_SEGUN_PLAN")
    def test_completo(self):self.assertEqual(despliegue.demo()["completo"],"ACEPTACION_PENDIENTE_REVISION")
    def test_sin_autorizacion(self):self.assertEqual(despliegue.decidir(False,True,True,True,True,True),"SIN_AUTORIZACION")
    def test_canario(self):self.assertEqual(despliegue.decidir(True,True,True,True,False,False),"REQUIERE_CANARIO")
class Timeline(unittest.TestCase):
    def test_duracion(self):self.assertEqual(timeline.demo()["misma_arranque"],60)
    def test_otro_boot(self):self.assertIsNone(timeline.demo()["otro_arranque"])
    def test_utc(self):self.assertTrue(timeline.demo()["utc_retrocede"])
class Bash(unittest.TestCase):
    def test_sintaxis(self):
        f=Path(__file__).resolve().parents[1]/"codigo/bash_aula.sh"
        self.assertEqual(subprocess.run(["bash","-n",str(f)],capture_output=True,timeout=5).returncode,0)
    def test_resultado(self):
        f=Path(__file__).resolve().parents[1]/"codigo/bash_aula.sh"
        r=subprocess.run(["bash",str(f)],check=True,capture_output=True,text=True,timeout=5)
        self.assertEqual(r.stdout.splitlines(),["modo=600","copia_igual=si"])
class Integrador(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.d=integrador.demo()
    def test_locales(self):self.assertEqual(self.d["locales"],23)
    def test_total(self):self.assertEqual(self.d["total"],38)
    def test_gate(self):self.assertEqual(self.d["gate"],"PENDIENTE")
    def test_sshd(self):self.assertEqual(self.d["controles"]["sshd_efectivo"],"NO_EJECUTADO")
