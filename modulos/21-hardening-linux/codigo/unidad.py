"""Verificación estática nativa de systemd unit temporal. NO start ni daemon-reload."""
import tempfile,subprocess
from pathlib import Path
UNIT="""[Unit]
Description=Servicio de aula que nunca se inicia
DefaultDependencies=no
[Service]
Type=oneshot
ExecStart=/usr/bin/true
NoNewPrivileges=yes
PrivateTmp=yes
ProtectSystem=strict
ProtectHome=yes
CapabilityBoundingSet=
UMask=0077
"""
def demo():
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/"aula-verify.service";p.write_text(UNIT)
        r=subprocess.run(["systemd-analyze","verify","--man=no","--generators=no","--recursive-errors=no",str(p)],
            capture_output=True,text=True,timeout=15)
        return {"sintaxis_aceptada":r.returncode==0,"diagnostico":bool(r.stderr.strip()),"iniciado":False}
if __name__=="__main__":print(demo())
