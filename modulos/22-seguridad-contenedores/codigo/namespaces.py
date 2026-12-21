"""Observa únicamente symlinks y registros de /proc/self; no crea namespaces."""
import os
def demo():
    kinds=("mnt","pid","net","user","ipc","uts","cgroup")
    names={k:os.readlink("/proc/self/ns/"+k).startswith(k+":[") for k in kinds}
    uid=os.geteuid()
    with open("/proc/self/uid_map") as f:
        maps=[tuple(map(int,line.split())) for line in f]
    own=any(inside<=uid<inside+length for inside,outside,length in maps)
    return {"tipos":names,"uid_propio_mapeado":own,"lineas_mapa":len(maps)}
if __name__=="__main__":print(demo())
