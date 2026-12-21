"""ssh-keygen real: par Ed25519 efímero, sólo compara fingerprint pública."""
import subprocess,tempfile
from pathlib import Path
def demo():
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/"aula"
        subprocess.run(["ssh-keygen","-q","-t","ed25519","-N","","-C","fixture","-f",str(p)],check=True,capture_output=True,timeout=10)
        pub=p.with_suffix(".pub")
        r=subprocess.run(["ssh-keygen","-lf",str(pub)],text=True,check=True,capture_output=True,timeout=5)
        tipo=r.stdout.split()[-1].strip("()")
        return {"tipo":tipo,"bits":int(r.stdout.split()[0]),"fingerprint_sha256":r.stdout.split()[1].startswith("SHA256:"),
                "privada_restringida":(p.stat().st_mode&0o777)==0o600,"publica":pub.read_text().startswith("ssh-ed25519 ")}
if __name__=="__main__":print(demo())
