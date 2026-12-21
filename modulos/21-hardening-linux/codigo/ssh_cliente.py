"""ssh -G evalúa configuración de cliente propia, NO abre SSH ni DNS."""
import subprocess,tempfile
from pathlib import Path
def demo():
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/"config";p.write_text("""Host aula
 HostName host-aula.invalid
 User fixture
 Port 22
 BatchMode yes
 IdentitiesOnly yes
 StrictHostKeyChecking yes
 ForwardAgent no
 CanonicalizeHostname no
Host *
 ForwardAgent yes
""");p.chmod(0o600)
        r=subprocess.run(["ssh","-G","-F",str(p),"aula"],check=True,capture_output=True,text=True,timeout=5)
        v={line.split(" ",1)[0]:line.split(" ",1)[1] for line in r.stdout.splitlines() if " " in line}
        return {k:v[k] for k in ("hostname","user","port","batchmode","identitiesonly","stricthostkeychecking","forwardagent")}
if __name__=="__main__":print(demo())
