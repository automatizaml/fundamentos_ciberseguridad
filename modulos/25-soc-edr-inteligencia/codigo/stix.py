"""Perfil cerrado de objetos STIX 2.1 indicador de hash, no validador completo."""
import re,uuid
from datetime import datetime
def ts(s):
    if not isinstance(s,str) or not s.endswith("Z"):raise ValueError("UTC")
    return datetime.fromisoformat(s[:-1]+"+00:00")
def validate(x):
    req={"type","spec_version","id","created","modified","pattern","pattern_type","valid_from","valid_until","revoked"}
    if set(x)!=req or x["type"]!="indicator" or x["spec_version"]!="2.1" or x["pattern_type"]!="stix" or type(x["revoked"])!=bool:raise ValueError("profile")
    prefix,sep,uid=x["id"].partition("--")
    if prefix!="indicator" or not sep or uuid.UUID(uid).version!=4:raise ValueError("id")
    if ts(x["modified"])<ts(x["created"]) or ts(x["valid_until"])<=ts(x["valid_from"]):raise ValueError("time")
    m=re.fullmatch(r"\[file:hashes\.'SHA-256' = '([0-9a-f]{64})'\]",x["pattern"])
    if not m:raise ValueError("pattern")
    return m[1]
def fixture():
    from hashes import sha256
    return dict(type="indicator",spec_version="2.1",id="indicator--12345678-1234-4234-8234-123456789abc",created="2026-12-25T00:00:00Z",modified="2026-12-25T00:00:00Z",pattern="[file:hashes.'SHA-256' = '"+sha256(b"aula documento\n")+"']",pattern_type="stix",valid_from="2026-12-25T00:00:00Z",valid_until="2026-12-26T00:00:00Z",revoked=False)
def demo():return {"accepted":validate(fixture()),"profile":"STIX subset local"}
if __name__=="__main__":print(demo())
