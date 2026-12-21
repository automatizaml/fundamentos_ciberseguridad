"""Compuerta de liberación acotada: evidencia ligada a contenido exacto."""
import re
from dataclasses import dataclass
CHECKS=frozenset({"dfd","trazabilidad","config","sast","sca","sbom","archivo","procedencia","cicd","contrato"})
@dataclass(frozen=True)
class Evidencia:
    control:str
    revision:str
    artefacto:str
    resultado:str
def evaluar(evidencias,revision,artefacto,revision_candidato,artefacto_candidato,aprobacion):
    if any(type(x) is not str or not re.fullmatch(r"[0-9a-f]{64}",x) for x in (revision,artefacto,revision_candidato,artefacto_candidato)):
        return "IDENTIDAD_INVALIDA"
    if (revision,artefacto)!=(revision_candidato,artefacto_candidato):return "ARTEFACTO_DISTINTO"
    controles=[e.control for e in evidencias]
    if len(set(controles))!=len(controles) or set(controles)!=CHECKS:return "COBERTURA_INCOMPLETA"
    if any((e.revision,e.artefacto)!=(revision,artefacto) for e in evidencias):return "EVIDENCIA_DISTINTA"
    if any(e.resultado=="FALLA" for e in evidencias):return "DETENER"
    if any(e.resultado!="PASA" for e in evidencias):return "PENDIENTE"
    return "CANDIDATO_SIMBOLICO" if aprobacion is True else "REVISION_HUMANA"
def ejemplo():
    r="a"*64;z="b"*64;e=[Evidencia(k,r,z,"PASA") for k in CHECKS]
    return [evaluar(e,r,z,r,z,False),evaluar(e,r,z,r,"c"*64,False)]
if __name__=="__main__":print(ejemplo())
