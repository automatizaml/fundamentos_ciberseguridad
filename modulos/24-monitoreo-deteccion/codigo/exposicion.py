"""Formato texto de métricas de fixture y parsing restringido, sin socket."""
import re
def exposition(count,errors):
    if type(count)!=int or type(errors)!=int or not 0<=errors<=count:raise ValueError("contador")
    return f"# HELP aula_requests_total Solicitudes ficticias\n# TYPE aula_requests_total counter\naula_requests_total{{outcome=\"success\"}} {count-errors}\naula_requests_total{{outcome=\"error\"}} {errors}\n"
def read(s):
    p=re.compile(r'aula_requests_total\{outcome="(success|error)"\} ([0-9]+)')
    out={}
    for line in s.splitlines():
        if line.startswith("#"):continue
        m=p.fullmatch(line)
        if not m or m[1] in out:raise ValueError("perfil")
        out[m[1]]=int(m[2])
    if set(out)!={"success","error"}:raise ValueError("faltante")
    return out
def demo():return {"text":exposition(100,3),"samples":read(exposition(100,3))}
if __name__=="__main__":print(demo())
