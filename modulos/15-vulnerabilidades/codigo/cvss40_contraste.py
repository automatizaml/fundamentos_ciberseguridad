"""Contraste opcional de Python con una revisión fijada de FIRST, sin red."""
import argparse,json,subprocess,tempfile
from collections import Counter
from decimal import Decimal as D
from itertools import product
from pathlib import Path
from random import Random
from cvss40 import BASE,THREAT,ENV,SUP,parse
from cvss40_puntuacion import ARCHIVOS,git_blob,cargar_tablas,calcular
from cvss40_validacion import FIXTURE

REFERENCIA={**{f:h for f,(_,h) in ARCHIVOS.items()},
           "cvss_score.js":"80ba4bade603324eec196f1fac1c736e22dd63a5"}
# Adaptador original. No incluye código ni tablas de FIRST.
NODE=r"""
const fs=require('node:fs'),vm=require('node:vm'),readline=require('node:readline');
const ctx=vm.createContext(Object.create(null),{codeGeneration:{strings:false,wasm:false}});
for(const f of ['cvss_lookup.js','max_composed.js','max_severity.js','cvss_score.js']){
  vm.runInContext(fs.readFileSync(process.argv[1]+'/'+f,'utf8'),ctx,{filename:f,timeout:5000});
}
const lines=readline.createInterface({input:process.stdin,crlfDelay:Infinity});
(async()=>{for await(const line of lines){
  const v=JSON.parse(line), macro=ctx.macroVector(v);
  const score=ctx.cvss_score(v,ctx.cvssLookup_global,ctx.maxSeverity,macro);
  console.log(JSON.stringify([macro,score]));
}})();
"""
def vector(m):
    return "CVSS:4.0/"+"/".join(k+":"+v for k,v in m.items())

def casos():
    # El caso adicional frontera_binaria ya está en la enumeración base.
    for c in json.loads(FIXTURE.read_text())["casos"]:
        if c["id"]!="frontera_binaria":yield "ejemplo",c["vector"]
    for valores in product(*BASE.values()):
        yield "base",vector(dict(zip(BASE,valores)))
    rng=Random(415)
    for _ in range(12000):
        m={k:rng.choice(v) for k,v in BASE.items()}
        for k,vs in {**THREAT,**ENV,**SUP}.items():
            if rng.random()<.6:m[k]=rng.choice(vs)
        yield "aleat",vector(m)

def contrastar(datos):
    with tempfile.TemporaryDirectory(prefix="cvss40-") as tmp:
        p=Path(tmp)
        for f,h in REFERENCIA.items():
            with (datos/f).open("rb") as entrada:raw=entrada.read(65537)
            if len(raw)>65536 or git_blob(raw)!=h:raise ValueError("referencia distinta: "+f)
            (p/f).write_bytes(raw)
        tablas=cargar_tablas(p)
        entrada=p/"entrada.ndjson"; salida=p/"salida.ndjson"
        with entrada.open("w") as e:
            for _,v in casos():e.write(json.dumps(parse(v))+"\n")
        with entrada.open() as e,salida.open("w") as s:
            subprocess.run(["node","-e",NODE,str(p)],stdin=e,stdout=s,check=True,timeout=180)
        cnt=Counter(total=0,coinciden=0,dif_macro=0,dif_score=0,dif_decimal=0)
        with salida.open() as s:
            for (tipo,v),linea in zip(casos(),s,strict=True):
                macro,score=json.loads(linea); score=D(str(score)); z=calcular(v,tablas)
                cnt["total"]+=1;cnt[tipo]+=1
                cnt["dif_macro"]+=z["macro"]!=macro
                cnt["dif_score"]+=z["score"]!=score
                cnt["dif_decimal"]+=z["score_decimal"]!=score
                cnt["coinciden"]+=(z["macro"],z["score"])==(macro,score)
        return dict(cnt)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--datos",required=True,type=Path)
    r=contrastar(p.parse_args().datos)
    print(json.dumps(r,indent=2))
    if r["total"]!=r["coinciden"]:raise SystemExit(1)
if __name__=="__main__":main()
