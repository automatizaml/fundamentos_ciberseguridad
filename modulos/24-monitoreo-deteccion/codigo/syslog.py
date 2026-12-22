"""Subconjunto explícito RFC5424 con SD NILVALUE; no receptor de red."""
import re
from evento import parse_time
PAT=re.compile(r"^<([0-9]{1,3})>1 (\S+) (\S+) (\S+) (\S+) (\S+) - (.{1,160})$")
LINE="<34>1 2026-12-22T10:00:00Z aula-host auth 42 ID47 - login denied"
def decode(line):
    if not isinstance(line,str) or len(line)>512 or any(c in line for c in "\r\n\x00"):raise ValueError("línea")
    m=PAT.fullmatch(line)
    if not m or int(m[1])>191:raise ValueError("perfil")
    n=int(m[1]);parse_time(m[2])
    return dict(facility=n//8,severity=n%8,time=m[2],host=m[3],app=m[4],pid=m[5],msgid=m[6],message=m[7])
def demo():return decode(LINE)
if __name__=="__main__":print(demo())
