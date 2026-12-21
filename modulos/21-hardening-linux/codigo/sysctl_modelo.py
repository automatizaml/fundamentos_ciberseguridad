"""Baseline ilustrativa de observación, ningún write a /proc/sys."""
ESPERADO={"fs.protected_symlinks":"1","fs.protected_hardlinks":"1","kernel.yama.ptrace_scope":"1",
          "net.ipv4.ip_forward":"0"}
def evaluar(v):
    return {k:"PENDIENTE" if k not in v else ("COINCIDE" if v[k]==x else "REVISAR") for k,x in ESPERADO.items()}
def demo():return evaluar({"fs.protected_symlinks":"1","fs.protected_hardlinks":"1","net.ipv4.ip_forward":"1"})
if __name__=="__main__":print(demo())
