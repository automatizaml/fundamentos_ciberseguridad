"""Bytes sintéticos, hashes SHA-256; manifiesto canónico de aula."""
import hashlib,json,hmac
def sha(data): return hashlib.sha256(data).hexdigest()
def canonical(x): return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False).encode()
def manifest(files):
    return {k:{"sha256":sha(v),"size":len(v)} for k,v in sorted(files.items())}
def verify(files,expected):
    actual=manifest(files)
    return {"missing":sorted(set(expected)-set(actual)),"extra":sorted(set(actual)-set(expected)),"changed":sorted(k for k in expected.keys()&actual.keys() if expected[k]!=actual[k])}
def seal(obj,key): return hmac.new(key,canonical(obj),"sha256").hexdigest()
def check(obj,key,tag): return hmac.compare_digest(seal(obj,key),tag)
