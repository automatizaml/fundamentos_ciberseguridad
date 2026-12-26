"""Huella de bytes de fixture, no descarga ni muestra ejecutable."""
import hashlib
def sha256(data):return hashlib.sha256(data).hexdigest()
def classify(data,approved):
    h=sha256(data)
    return "APPROVED_BYTES" if h in approved else "REVIEW_BYTES"
def demo():
    base=b"aula documento\n";approved={sha256(base)}
    return {"hash":sha256(base),"same":classify(base,approved),"changed":classify(base+b"!",approved)}
if __name__=="__main__":print(demo())
