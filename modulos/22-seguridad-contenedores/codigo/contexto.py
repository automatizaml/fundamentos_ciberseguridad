"""Construye contexto cerrado determinista de dos archivos propios; no invoca builder."""
import hashlib, tempfile
from pathlib import Path
ALLOW={"app.py","requirements.lock"}
def manifest(root):
    result={}
    for name in sorted(ALLOW):
        p=root/name
        if p.is_symlink() or not p.is_file() or p.stat().st_size>1024:raise ValueError("archivo")
        result[name]=hashlib.sha256(p.read_bytes()).hexdigest()
    return result
def demo():
    with tempfile.TemporaryDirectory() as d:
        root=Path(d);(root/"app.py").write_text("print('aula')\n");(root/"requirements.lock").write_text("# fixture\n");(root/"no-incluir.txt").write_text("publico de prueba")
        m=manifest(root)
        return {"nombres":list(m),"determinista":m==manifest(root),"excluido":"no-incluir.txt" not in m}
if __name__=="__main__":print(demo())
