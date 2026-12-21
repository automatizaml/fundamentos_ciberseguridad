"""PR_SET_NO_NEW_PRIVS real sólo en hijo que finaliza; no intenta elevar."""
import subprocess,sys,json
def demo():
    s="""import ctypes,json
lib=ctypes.CDLL(None,use_errno=True)
assert lib.prctl(38,1,0,0,0)==0
assert lib.prctl(39,0,0,0,0)==1
from pathlib import Path
v=next(x for x in Path('/proc/self/status').read_text().splitlines() if x.startswith('NoNewPrivs:'))
print(json.dumps({'pr_get':1,'proc':v.split()[-1]=='1'}))
"""
    r=subprocess.run([sys.executable,"-B","-c",s],check=True,capture_output=True,text=True,timeout=5)
    return json.loads(r.stdout)
if __name__=="__main__":print(demo())
