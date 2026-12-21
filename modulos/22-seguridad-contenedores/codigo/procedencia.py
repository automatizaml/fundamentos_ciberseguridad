"""Contrato de procedencia inspirado en SLSA, no attestation SLSA conforme."""
from oci import digest
def check(p,artifact,commit):
    return (p.get("subject")==artifact and p.get("source")==commit and p.get("builder")=="builder-aprobado" and p.get("build_type")=="aula-v1" and p.get("materials")==["base-fijada","lock-fijado"])
def demo():
    d=digest(b"artefacto")
    p={"subject":d,"source":"a"*40,"builder":"builder-aprobado","build_type":"aula-v1","materials":["base-fijada","lock-fijado"]}
    return {"contrato":check(p,d,"a"*40),"otro_builder":check(p|{"builder":"otro"},d,"a"*40),"otro_commit":check(p,d,"b"*40)}
if __name__=="__main__":print(demo())
