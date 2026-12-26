"""Hash de manifiesto local de bytes artificiales, no recolecta host."""
import hashlib,json,tempfile
from pathlib import Path
def create(payload):
    return {"name":"event.txt","length":len(payload),"sha256":hashlib.sha256(payload).hexdigest()}
def verify(payload,manifest):return manifest==create(payload)
def demo():
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/"event.txt";p.write_bytes(b"evento aula");m=create(p.read_bytes())
        return {"intact":verify(p.read_bytes(),m),"changed":verify(p.read_bytes()+b"!",m),"manifest":json.dumps(m,sort_keys=True)}
if __name__=="__main__":print(demo())
