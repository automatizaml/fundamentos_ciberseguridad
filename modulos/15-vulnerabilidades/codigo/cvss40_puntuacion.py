"""Cálculo didáctico CVSS 4.0 con tablas de referencia externas, local y sin eval.

Se requiere la revisión exacta de los tres archivos de datos FIRST identificados
en 21-cvss40-puntuacion.md. No se incorporan esos archivos al repositorio.
"""
from dataclasses import dataclass
from decimal import Decimal as D, ROUND_HALF_UP, localcontext
from hashlib import sha1
from pathlib import Path
import argparse,json,re,math
from cvss40 import parse,efectivo,macrovector,nomenclatura,V

# Identidad Git del contenido de referencia, no firma ni prueba de autenticidad.
ARCHIVOS={
    "cvss_lookup.js":("cvssLookup_global","aecacfc340aac0061308903d07ea60624d81f55a"),
    "max_composed.js":("maxComposed","fc62609dcfa5bac5a74bc3d7fd908cf491d4817b"),
    "max_severity.js":("maxSeverity","f96f4076ef911542b0765232f05978e3874d7205"),
}
ORDEN={"AV":"NALP","PR":"NLH","UI":"NPA","AC":"LH","AT":"NP",
       **{k:"HLN" for k in ("VC","VI","VA","SC")},
       **{k:"SHLN" for k in ("SI","SA")},
       **{k:"HML" for k in ("CR","IR","AR")},"E":"APU"}
GRUPOS=(("EQ1",("AV","PR","UI")),("EQ2",("AC","AT")),
        ("EQ3+EQ6",("VC","VI","VA","CR","IR","AR")),
        ("EQ4",("SC","SI","SA")),("EQ5",("E",)))

@dataclass(frozen=True)
class Tablas:
    puntuaciones:dict
    maximos:dict
    profundidades:dict

def git_blob(datos):
    return sha1(b"blob "+str(len(datos)).encode()+b"\0"+datos).hexdigest()

def leer_literal(ruta,nombre,sha):
    """Acepta únicamente bytes de la revisión fijada, y un objeto de datos."""
    with Path(ruta).open("rb") as f:
        raw=f.read(65537)
    if len(raw)>65536 or git_blob(raw)!=sha:
        raise ValueError("archivo de referencia distinto: verificar revisión exacta")
    # Las tablas fijadas son objetos literales JS, sin cómputo. Adaptar
    # comentarios, claves numéricas no entrecomilladas y comas finales a JSON.
    s=re.sub(r"(?m)^\s*//[^\n]*","",raw.decode("utf-8")).strip()
    m=re.fullmatch(re.escape(nombre)+r"\s*=\s*(\{.*\})\s*;?",s,re.S)
    if m is None: raise ValueError("formato de tabla")
    obj=re.sub(r'(?<=[{,])\s*(\d+)\s*:',r'"\1":',m.group(1))
    obj=re.sub(r",\s*([}\]])",r"\1",obj)
    def sin_duplicados(pares):
        d={}
        for k,v in pares:
            if k in d: raise ValueError("clave repetida")
            d[k]=v
        return d
    return json.loads(obj,parse_float=D,parse_int=D,object_pairs_hook=sin_duplicados)

def cargar_tablas(directorio):
    p=Path(directorio)
    return Tablas(*(leer_literal(p/f,n,h) for f,(n,h) in ARCHIVOS.items()))

def segmentos(clase,t):
    """Asociar grupos (EQ3+EQ6 juntos) a máximos y profundidades de referencia."""
    a,b,c,d,e,f=clase
    return (
       (t.maximos["eq1"][a],t.profundidades["eq1"][a]),
       (t.maximos["eq2"][b],t.profundidades["eq2"][b]),
       (t.maximos["eq3"][c][f],t.profundidades["eq3eq6"][c][f]),
       (t.maximos["eq4"][d],t.profundidades["eq4"][d]),
       (t.maximos["eq5"][e],t.profundidades["eq5"][e]),
    )

def distancia(grupo,actual,maximos):
    """Escoger un máximo dominante; devolver distancia en pasos ordinales."""
    for s in maximos:
        alto=dict(x.split(":") for x in s.strip("/").split("/"))
        diferencias=[ORDEN[k].index(actual[k])-ORDEN[k].index(alto[k]) for k in grupo]
        if min(diferencias)>=0:
            return sum(diferencias),{k:alto[k] for k in grupo}
    raise ValueError("no existe máximo dominante en los datos")

def vecinos(clase):
    """Vecinos inmediatos de la clase; dos alternativas cuando EQ3/EQ6=00."""
    def aumentar(*posiciones):
        x=list(map(int,clase))
        for i in posiciones:x[i]+=1
        return "".join(map(str,x))
    conjunta={
        ("0","0"):(aumentar(5),aumentar(2)),
        ("0","1"):(aumentar(2),),
        ("1","0"):(aumentar(5),),
        ("1","1"):(aumentar(2),),
        ("2","1"):(),
    }
    return ((aumentar(0),),(aumentar(1),),conjunta[(clase[2],clase[5])],
            (aumentar(3),),(aumentar(4),))

def suma_secuencial(valores):
    # No usar sum(float): Python 3.12 puede aplicar suma compensada.
    acumulado=0.0
    for x in valores: acumulado+=x
    return acumulado

def nivel_binario(k,v):
    # Igual tabla ordinal que FIRST, incluida la escala SC iniciada en .1.
    # Convertir unidades a décimas por división, no multiplicación por .1.
    return (ORDEN[k].index(v)+(1 if k=="SC" else 0))/10.0

def redondear_binario_positivo(x):
    """Replica el desempate hacia arriba de Math.round para un valor >=0."""
    entero=math.floor(x)
    return entero+(x-entero>=0.5)

def calcular(vector,t):
    m=parse(vector)
    b=efectivo(m)
    clase=macrovector(m)
    if all(b[k]=="N" for k in ("VC","VI","VA","SC","SI","SA")):
        return {"tipo":nomenclatura(m),"macro":clase,"valor_clase":None,
                "grupos":[],"promedio":D(0),"previo":D(0),"score_decimal":D("0.0"),"previo_binario":0.0,"score":D("0.0")}
    inicio=D(t.puntuaciones[clase])
    grupos=[]; reducciones_binarias=[]
    with localcontext() as ctx:
        ctx.prec=50
        for (nombre,camp),(maximos,p),vs in zip(GRUPOS,segmentos(clase,t),vecinos(clase)):
            dist,alto=distancia(camp,b,maximos)
            opciones=[(D(t.puntuaciones[v]),v) for v in vs if v in t.puntuaciones]
            mejor=max(opciones) if opciones else None
            reduccion=None if mejor is None else (inicio-mejor[0])*D(dist)/D(p)
            # Segundo camino aritmético: mismo orden de operaciones binarias
            # de la referencia, para contrastar empates de redondeo.
            dbin=suma_secuencial(nivel_binario(k,b[k])-nivel_binario(k,alto[k]) for k in camp)
            rbin=None if mejor is None else (float(inicio)-float(mejor[0]))*(dbin/(float(p)*0.1))
            reducciones_binarias.append(0.0 if rbin is None else rbin)
            grupos.append({"grupo":nombre,"maximo":alto,"distancia_pasos":dist,
                           "profundidad_pasos":p,"vecino":mejor[1] if mejor else None,
                           "valor_vecino":mejor[0] if mejor else None,"reduccion":reduccion,"reduccion_binaria":rbin})
        validas=[x["reduccion"] for x in grupos if x["reduccion"] is not None]
        promedio=sum(validas,D(0))/len(validas) if validas else D(0)
        previo=min(D(10),max(D(0),inicio-promedio))
        score_decimal=previo.quantize(D(".1"),rounding=ROUND_HALF_UP)
        media_binaria=suma_secuencial(reducciones_binarias)/len(validas) if validas else 0.0
        previo_binario=min(10.0,max(0.0,float(inicio)-media_binaria))
        score=D(redondear_binario_positivo(previo_binario*10.0))/10
    return {"tipo":nomenclatura(m),"macro":clase,"valor_clase":inicio,"grupos":grupos,
            "promedio":promedio,"previo":previo,"score_decimal":score_decimal,"previo_binario":previo_binario,"score":score.quantize(D(".1"))}

def main():
    p=argparse.ArgumentParser(description="Puntuación CVSS 4.0 didáctica con datos fijados")
    p.add_argument("--datos",type=Path,required=True,help="Directorio local con las tres tablas verificadas")
    args=p.parse_args()
    # Ejemplo fijo, sin CVE ni metadatos de activos externos.
    print(json.dumps(calcular(V+"/E:P/CR:M",cargar_tablas(args.datos)),default=str,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
