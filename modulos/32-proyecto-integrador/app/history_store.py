"""Objetos cifrados locales: publicación exclusiva y durable, no WORM físico."""
import fcntl
import os
import secrets
import stat
from pathlib import Path
from .archive_tiers import MAX_BLOB,hexstr,require,read_at,write_at
from .history_schema import TENANTS
from .log_reader import private_dir

class Store:
    def __init__(self,path):self.path=Path(path)
    def name(self,t,b):
        require(t in TENANTS and hexstr(b,64),"OBJECT_SCOPE")
        return t+"-"+b+".enc"
    def get(self,t,b):
        with private_dir(self.path) as fd:return read_at(fd,self.name(t,b),MAX_BLOB)
    def put_once(self,t,b,blob):
        name=self.name(t,b);require(35<=len(blob)<=MAX_BLOB,"OBJECT_BOUND")
        with private_dir(self.path) as fd:
            lock=os.open(".writer.lock",os.O_CREAT|os.O_RDWR|os.O_NOFOLLOW|os.O_CLOEXEC|os.O_NONBLOCK,0o600,dir_fd=fd)
            try:
                st=os.fstat(lock)
                require(stat.S_ISREG(st.st_mode) and st.st_uid==os.getuid() and not st.st_mode&0o077 and st.st_nlink==1,"OBJECT_LOCK")
                fcntl.flock(lock,fcntl.LOCK_EX)
                try:
                    existing=read_at(fd,name,MAX_BLOB)
                    os.fsync(fd)
                    return existing
                except FileNotFoundError:pass
                tmp=".tmp-"+secrets.token_hex(16)
                try:
                    write_at(fd,tmp,blob)
                    os.rename(tmp,name,src_dir_fd=fd,dst_dir_fd=fd)
                    os.fsync(fd)
                finally:
                    try:os.unlink(tmp,dir_fd=fd)
                    except FileNotFoundError:pass
                published=read_at(fd,name,MAX_BLOB)
                require(published==blob,"OBJECT_READBACK")
                return published
            finally:os.close(lock)

def prepare_storage(root):
    root=Path(root)
    with private_dir(root) as fd:
        require("history.kms.json" not in os.listdir(fd),"HISTORY_REMOTE_ALREADY_CONFIGURED")
        os.mkdir("history",0o700,dir_fd=fd)
        write_at(fd,"history.key",secrets.token_hex(32).encode())
        os.fsync(fd)
    return load_storage(root)

def load_storage(root,optional=False,write=False):
    root=Path(root)
    names=("history.s3.read.json","history.s3.write.json")
    remote=any(os.path.lexists(root/n) for n in names)
    if optional and not remote and not os.path.lexists(root/"history") and not os.path.lexists(root/"history.key") and not os.path.lexists(root/"history.kms.json"):return None
    from .history_keys import read_runtime_key
    key=read_runtime_key(root)
    if remote:
        from .custody import load_config
        with private_dir(root) as fd:record=read_at(fd,names[1 if write else 0],16384)
        return load_config(record,write),key
    with private_dir(root/"history"):pass
    return Store(root/"history"),key
