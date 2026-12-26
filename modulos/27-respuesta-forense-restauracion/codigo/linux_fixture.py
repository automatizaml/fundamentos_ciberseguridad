"""Perfil de eventos Linux de aula, no lectura de journal o /proc."""
import re
PAT=re.compile(r"LAB27 unit=([a-z0-9.-]{1,40}) action=(start|stop|reload) result=(ok|error) ref=([a-z0-9-]{1,24})")
def parse(line):
    m=PAT.fullmatch(line)
    return None if not m else dict(unit=m[1],action=m[2],result=m[3],ref=m[4])
