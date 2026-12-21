"""Integración de condiciones locales y pendientes, nunca acredita Docker runtime."""
from oci import demo as oci
from capas import demo as capas
from plataforma import demo as platform
from namespaces import demo as ns
from uidmap import demo as uid
from cgroup import demo as cg
from runtime import demo as runtime
from virtualizacion import demo as vm
from red import demo as net
from puertos import demo as port
from volumen import demo as vol
from secretos import demo as secrets
from health import demo as health
from contexto import demo as context
from dockerfile import demo as df
from cache import demo as cache
from compose_modelo import demo as compose
from sbom import demo as sbom
from vex import demo as vex
from firma import demo as sign
from procedencia import demo as prov
from workflow import demo as ci
from git_aula import demo as git
from rollout import demo as rollout
from backup import demo as backup
from telemetria import demo as tele
from egreso import demo as egress
from sonda import demo as probe
def demo():
    checks={"oci":oci()["reproducible"],"capas":capas()["bytes_en_capa_anterior"],"plataforma":platform()["distintos"],"ns_propio":all(ns()["tipos"].values()),"uid":uid()["app"]==110001,"cgroup_modelo":cg()["cpu_equivalente"]==1.5,"runtime_modelo":runtime()["base"]==[],"vm_modelo":vm()["api"]=="CONTENEDOR_EVALUAR","red_modelo":not net()["proxy_db"],"puertos":port()["v6"]=="TODAS_INTERFACES","volumen":not vol()["escritura_api"],"secretos":not secrets()["antigua"],"health":health()["estados"][-2]=="unhealthy","contexto":context()["excluido"],"dockerfile":df()["aceptado"]==[],"cache":cache()["cambio_codigo"],"compose":compose()["perfil"]==[],"sbom":sbom()["cambiados"]==["api"],"vex":vex()["vencida"]=="BLOQUEAR","firma":sign()["firma_valida"] and not sign()["alterado"],"procedencia":prov()["contrato"],"workflow":ci()["pr"]==[],"git":git()["padre"],"rollout":rollout()["rollback"],"backup":backup()["restore"],"telemetria":tele()["contenido_omitido"],"egreso":not egress()["db"]}
    checks["sonda_nativa"]=probe()["sin_interp"]
    pending="engine daemon_rootless runtime_oci seccomp_kernel cgroups_runtime aislamiento namespaces_nuevos red_real publish_real firewall_real volumes_runtime compose_cli buildkit secreto_runtime registry pull_platform sbom_scanner trivy cosign sigstore ci_runner restore_db canary_real".split()
    return {"local":sum(checks.values()),"total":len(checks)+len(pending),"checks":{k:"PASA_LOCAL" if v else "FALLA" for k,v in checks.items()}|{k:"NO_EJECUTADO" for k in pending},"gate":"PENDIENTE"}
if __name__=="__main__":print(demo())
