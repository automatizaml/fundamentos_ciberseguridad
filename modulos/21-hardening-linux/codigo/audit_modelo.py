"""Agrupa records sintéticos por ID de evento, no lee audit.log."""
def agrupar(records):
    out={}
    for r in records:
        if set(r)!={"id","tipo","resultado"} or r["tipo"] not in {"SYSCALL","PATH","CWD"}:continue
        out.setdefault(r["id"],set()).add(r["tipo"])
    return {k:sorted(v) for k,v in sorted(out.items())}
def demo():
    return agrupar([{"id":"a1","tipo":"SYSCALL","resultado":"yes"},{"id":"a1","tipo":"PATH","resultado":"fixture"},
                   {"id":"a2","tipo":"SYSCALL","resultado":"no"},{"id":"a2","tipo":"otro","resultado":"ignorar"}])
if __name__=="__main__":print(demo())
