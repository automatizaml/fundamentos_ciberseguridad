"""Decodifica tres bits conocidos de una máscara SINTÉTICA."""
CAPS={"CHOWN":0,"NET_BIND_SERVICE":10,"SYS_ADMIN":21,"SYS_PTRACE":19}
def nombres(mascara):
    if type(mascara) is not int or mascara<0:raise ValueError("máscara")
    return sorted(k for k,v in CAPS.items() if mascara&(1<<v))
def evaluar(mascara):
    return not bool(mascara&((1<<21)|(1<<19))) and bool(mascara&(1<<10))
def demo():
    m=1<<10
    return {"nombres":nombres(m),"perfil_minimo":evaluar(m),"excesivo":evaluar(m|(1<<21))}
if __name__=="__main__":print(demo())
