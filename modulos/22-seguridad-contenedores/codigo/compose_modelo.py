"""Perfil restrictivo de Compose en YAML, no implementación de Compose ni interpolación."""
import yaml,re
from oci import digest
IMAGE="registry.aula.invalid/api@"+digest(b"api-ficticia")
GOOD=f"""services:
  api:
    image: {IMAGE}
    user: "10001:10001"
    read_only: true
    cap_drop: [ALL]
    security_opt: ["no-new-privileges:true"]
    networks: [front]
    tmpfs: ["/tmp:rw,noexec,nosuid,size=16m"]
    mem_limit: 256m
    pids_limit: 64
networks:
  front: {{}}
"""
class Loader(yaml.SafeLoader):pass
def unique(loader,node):
    result={}
    for k,v in node.value:
        key=loader.construct_object(k)
        if not isinstance(key,str) or key in result:raise ValueError("clave repetida/no textual")
        result[key]=loader.construct_object(v)
    return result
Loader.add_constructor("tag:yaml.org,2002:map",unique)
def parse(text):
    if not isinstance(text,str) or len(text)>4096 or "${" in text:raise ValueError("cuota/interpolacion")
    for token in yaml.scan(text):
        if isinstance(token,(yaml.tokens.AliasToken,yaml.tokens.AnchorToken,yaml.tokens.TagToken)):raise ValueError("alias/tag")
    data=yaml.load(text,Loader=Loader)
    if not isinstance(data,dict):raise ValueError("mapa")
    return data
def check(text):
    d=parse(text)
    expected=parse(GOOD)
    if set(d)!={"services","networks"} or not isinstance(d.get("services"),dict) or set(d["services"])!={"api"} or not isinstance(d["services"]["api"],dict):return ["estructura"]
    s=d["services"]["api"];e=expected["services"]["api"]
    bad=[k for k in sorted(set(s)|set(e)) if type(s.get(k))!=type(e.get(k)) or s.get(k)!=e.get(k)]
    if d["networks"]!=expected["networks"]:bad.append("redes")
    return bad
def demo():return {"perfil":check(GOOD),"privileged":check(GOOD.replace("read_only: true","read_only: false\n    privileged: true"))}
if __name__=="__main__":print(demo())
