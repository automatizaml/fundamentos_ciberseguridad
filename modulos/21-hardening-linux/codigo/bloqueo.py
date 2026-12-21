"""flock real sobre mismo archivo temporal; dos descriptores independientes."""
import os,fcntl,tempfile
from pathlib import Path
def demo():
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/"lock";p.touch()
        with p.open("rb") as x,p.open("rb") as y:
            fcntl.flock(x,fcntl.LOCK_EX)
            try:
                try:fcntl.flock(y,fcntl.LOCK_EX|fcntl.LOCK_NB);bloqueado=False
                except BlockingIOError:bloqueado=True
            finally:fcntl.flock(x,fcntl.LOCK_UN)
            fcntl.flock(y,fcntl.LOCK_EX|fcntl.LOCK_NB)
            fcntl.flock(y,fcntl.LOCK_UN)
            return {"conflicto":bloqueado,"despues":True}
if __name__=="__main__":print(demo())
