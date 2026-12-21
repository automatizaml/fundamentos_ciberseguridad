"""Modelo DAC POSIX: no ACL, root/capabilities, SELinux, ni kernel real."""
def permitir(mode,owner,group,uid,groups,operacion):
    if uid==0 or operacion not in "rwx" or len(operacion)!=1:return False
    base=(mode>>6)&7 if uid==owner else ((mode>>3)&7 if group in groups else mode&7)
    return bool(base&{"r":4,"w":2,"x":1}[operacion])
def demo():
    return {"dueno_w":permitir(0o640,10,20,10,{20},"w"),
            "grupo_r":permitir(0o640,10,20,11,{20},"r"),
            "grupo_w":permitir(0o640,10,20,11,{20},"w"),
            "otro_r":permitir(0o640,10,20,12,{30},"r")}
if __name__=="__main__":print(demo())
