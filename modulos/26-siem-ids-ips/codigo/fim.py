"""FIM exclusivamente de bytes propios; diferencia contenido y ausencia."""
import hashlib
def manifest(files):
    return {name:hashlib.sha256(value).hexdigest() for name,value in sorted(files.items())}
def diff(before,after):
    return {"new":sorted(after.keys()-before.keys()),"missing":sorted(before.keys()-after.keys()),"changed":sorted(k for k in before.keys()&after.keys() if before[k]!=after[k])}
