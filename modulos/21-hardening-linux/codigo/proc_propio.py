"""Lee únicamente /proc/self/status, no enumera procesos ni secretos."""
from pathlib import Path
def recortar(texto):
    valores={}
    for line in texto.splitlines():
        k,sep,v=line.partition(":")
        if sep and k in {"Uid","Gid","CapEff","CapPrm","NoNewPrivs","Seccomp"}:
            valores[k]=v.strip()
    return valores
def demo():
    v=recortar(Path("/proc/self/status").read_text())
    return {"uid_campos":len(v["Uid"].split()),"gid_campos":len(v["Gid"].split()),
            "cap_eff_hex":int(v["CapEff"],16)>=0,"nnp_valido":v["NoNewPrivs"] in {"0","1"},
            "seccomp_valido":v["Seccomp"] in {"0","1","2"}}
if __name__=="__main__":print(demo())
