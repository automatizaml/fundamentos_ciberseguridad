"""Decodificador de aula de formato fijo; no ejecuta regex del usuario."""
import re
PAT=re.compile(r"^LAB26 event=(auth|access) result=(allowed|denied) actor=([a-z0-9_-]{1,32})$")
def decode(line):
    m=PAT.fullmatch(line)
    if not m: return None
    return dict(event_type=m[1],outcome=m[2],actor=m[3])
