"""Gate local; clasifica por criterio, no certifica configuración real."""
import importlib
def demo():
    checks={
      "modo":("modos",lambda d:d["despues"]=="0600"),
      "dac_modelo":("dac",lambda d:d["dueno_w"] and not d["otro_r"]),
      "acl_modelo":("acl",lambda d:d["nombrado_r"] and not d["nombrado_w"]),
      "umask":("umask_aula",lambda d:d=={"archivo":"0600","directorio":"0700"}),
      "openat":("rutas_seguras",lambda d:d["regular"]=="fixture" and d["symlink"] is None),
      "rename":("reemplazo",lambda d:d["intacto"] and d["publicado"] and d["temporales"]==0),
      "flock":("bloqueo",lambda d:d["conflicto"] and d["despues"]),
      "proc_propio":("proc_propio",lambda d:all(d[k] for k in ("cap_eff_hex","nnp_valido","seccomp_valido"))),
      "cap_modelo":("capacidades",lambda d:d["perfil_minimo"] and not d["excesivo"]),
      "nnp_hijo":("no_new_privs",lambda d:d["pr_get"]==1 and d["proc"]),
      "rlimit_hijo":("limites",lambda d:all(d.values())),
      "ssh_keygen":("ssh_claves",lambda d:d["privada_restringida"] and d["tipo"]=="ED25519"),
      "ssh_cliente":("ssh_cliente",lambda d:d["forwardagent"]=="no" and d["stricthostkeychecking"] in ("yes","true")),
      "sudo_modelo":("sudo_politica",lambda d:d["aprobado"] and not d["otro"]),
      "systemd_sintaxis":("unidad",lambda d:d["sintaxis_aceptada"] and not d["iniciado"]),
      "red_modelo":("red_modelo",lambda d:d["https"] and not d["db_publica"]),
      "mac_modelo":("apparmor_modelo",lambda d:d["leer"] and not d["secretos"]),
      "dpkg":("versiones",lambda d:d["epoch"] and not d["rc"] and d["revision"]),
      "journal_modelo":("journal",lambda d:d["errores"]==1 and not d["mensaje_incluido"]),
      "audit_modelo":("audit_modelo",lambda d:d["a1"]==["PATH","SYSCALL"]),
      "integridad":("integridad",lambda d:all(d.values())),
      "restore":("respaldo",lambda d:d["restore"] and d["sha256"]),
      "cambio_modelo":("despliegue",lambda d:d["sin_consola"]=="BLOQUEADO" and d["sin_retest"]=="REVERTIR_SEGUN_PLAN"),
    }
    res={k:"PASA_LOCAL" if f(importlib.import_module(m).demo()) else "FALLA" for k,(m,f) in checks.items()}
    res.update({k:"NO_EJECUTADO" for k in ("sshd_efectivo","sesion_ssh_real","sudo_visudo","pam_real","acl_kernel","systemd_runtime","cgroups_runtime","sysctl_real","firewall_real","apparmor_real","auditd_real","journal_real","parches_reboot","restore_vps","consola_rollback")})
    return {"controles":res,"locales":sum(v=="PASA_LOCAL" for v in res.values()),"total":len(res),"gate":"PENDIENTE"}
if __name__=="__main__":print(demo())
