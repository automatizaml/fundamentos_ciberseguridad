"""Selección acotada de descriptores sintéticos por plataforma exacta."""
from oci import descriptor,MANIFEST
def choose(ds,os,arch,variant=None):
    matches=[d for d in ds if d.get("platform")==({"os":os,"architecture":arch}|({"variant":variant} if variant else {}))]
    if len(matches)!=1:raise ValueError("ausente o ambiguo")
    return matches[0]["digest"]
def demo():
    ds=[descriptor(MANIFEST,b"amd")|{"platform":{"os":"linux","architecture":"amd64"}},
        descriptor(MANIFEST,b"arm")|{"platform":{"os":"linux","architecture":"arm64","variant":"v8"}}]
    return {"amd":choose(ds,"linux","amd64")==ds[0]["digest"],"arm":choose(ds,"linux","arm64","v8")==ds[1]["digest"],"distintos":ds[0]["digest"]!=ds[1]["digest"]}
if __name__=="__main__":print(demo())
