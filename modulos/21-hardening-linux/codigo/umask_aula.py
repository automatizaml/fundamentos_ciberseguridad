"""umask de un subprocess propio, no cambia máscara del shell padre."""
import subprocess,sys,json
def demo():
    script="""import os,stat,tempfile,json
from pathlib import Path
with tempfile.TemporaryDirectory() as d:
 os.umask(0o077)
 p=Path(d)/'x'
 fd=os.open(p,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o666);os.close(fd)
 q=Path(d)/'sub';q.mkdir(mode=0o777)
 print(json.dumps({'archivo':format(stat.S_IMODE(p.stat().st_mode),'04o'),'directorio':format(stat.S_IMODE(q.stat().st_mode),'04o')}))
"""
    r=subprocess.run([sys.executable,"-B","-c",script],check=True,capture_output=True,text=True,timeout=5)
    return json.loads(r.stdout)
if __name__=="__main__":print(demo())
