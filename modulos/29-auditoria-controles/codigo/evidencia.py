"""Integridad y validez contextual de evidencias sintéticas."""
import hashlib,json
from plan import utc
def sha(data):
    if not isinstance(data,bytes) or len(data)>65536:raise ValueError("bounded bytes")
    return hashlib.sha256(data).hexdigest()
def canonical(record):return json.dumps(record,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False).encode()
def manifest(objects):return {k:sha(v) for k,v in sorted(objects.items())}
def verify(expected,observed):
    actual=manifest(observed);a=set(expected);b=set(actual)
    return {"missing":sorted(a-b),"extra":sorted(b-a),"changed":sorted(k for k in a&b if expected[k]!=actual[k])}
def admissible(e,req,asof,max_age_days):
    if type(max_age_days)!=int or max_age_days<0:raise ValueError("age")
    if any(e.get(k)!=req.get(k) for k in ("tenant","asset","criterion","environment")):return "WRONG_SCOPE"
    if e.get("method") not in req["methods"]:return "WRONG_METHOD"
    if not e.get("ref") or e.get("integrity") is not True or e.get("version")!=req.get("version"):return "REVIEW"
    age=(utc(asof)-utc(e["captured"])).total_seconds()
    if age<0:return "FUTURE"
    if age>max_age_days*86400:return "STALE"
    return "ADMISSIBLE"
def minimize(row):
    allowed=("id","asset","criterion","status","ref","tenant")
    return {k:row[k] for k in allowed if isinstance(row.get(k),str) and 0<len(row[k])<=128}
def chain(rows):
    head="0"*64;out=[];seen=set()
    for i,r in enumerate(rows):
        if r["id"] in seen:raise ValueError("duplicate")
        seen.add(r["id"]); body={"seq":i,"prev":head,"record":dict(r)}
        head=sha(canonical(body));out.append(body|{"hash":head})
    return out,head
def verify_chain(records,head):
    try:
        a,h=chain([e["record"] for e in records]);return a==records and h==head
    except (KeyError,TypeError,ValueError):return False
