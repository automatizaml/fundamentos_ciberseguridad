"""RLIMIT_NOFILE en hijo, jamás aumenta límites ni modifica proceso padre."""
import subprocess,sys,json
def demo():
    s="""import resource,json
soft,hard=resource.getrlimit(resource.RLIMIT_NOFILE)
target=min(soft,32) if soft!=resource.RLIM_INFINITY else 32
resource.setrlimit(resource.RLIMIT_NOFILE,(target,hard))
after,h=resource.getrlimit(resource.RLIMIT_NOFILE)
print(json.dumps({'limite_acotado':after<=32,'hard_igual':h==hard,'aplicado':after==target}))
"""
    p=subprocess.run([sys.executable,"-B","-c",s],capture_output=True,text=True,check=True,timeout=5)
    return json.loads(p.stdout)
if __name__=="__main__":print(demo())
