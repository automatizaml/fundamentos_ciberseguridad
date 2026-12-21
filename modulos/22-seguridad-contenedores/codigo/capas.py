"""Aplica dos changesets tar propios en memoria; no extrae ni monta."""
import io,tarfile
from oci import tar_bytes
def apply(layers):
    state={}
    for raw in layers:
        if len(raw)>65536:raise ValueError("cuota")
        additions={};deletes=set()
        with tarfile.open(fileobj=io.BytesIO(raw),mode="r:") as t:
            for i,m in enumerate(t):
                if i>=3 or not m.isfile() or m.size>128 or m.name not in {"base.txt","estado.txt",".wh.base.txt"}:raise ValueError("miembro")
                if m.name in additions or m.name in deletes:raise ValueError("duplicado")
                if m.name==".wh.base.txt":
                    if m.size!=0:raise ValueError("whiteout")
                    deletes.add(m.name);continue
                f=t.extractfile(m); b=f.read(129)
                if len(b)!=m.size:raise ValueError("size")
                additions[m.name]=b
        for k in deletes:state.pop(k[4:],None)
        state.update(additions)
    return state
def demo():
    a=tar_bytes({"base.txt":b"marcador-publico","estado.txt":b"v1"})
    b=tar_bytes({".wh.base.txt":b"","estado.txt":b"v2"})
    return {"estado":sorted(apply([a,b])),"valor":apply([a,b])["estado.txt"].decode(),"bytes_en_capa_anterior":b"marcador-publico" in a}
if __name__=="__main__":print(demo())
