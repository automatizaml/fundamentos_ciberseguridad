"""OCI Image Layout de datos propio, sin binarios ni ejecución; SHA256 de bytes exactos."""
import io,tarfile,gzip,json,hashlib
from pathlib import Path
import tempfile
PREFIX="application/vnd.oci."
INDEX=PREFIX+"image.index.v1+json"; MANIFEST=PREFIX+"image.manifest.v1+json"
CONFIG=PREFIX+"image.config.v1+json"; LAYER=PREFIX+"image.layer.v1.tar+gzip"
def digest(b):return "sha256:"+hashlib.sha256(b).hexdigest()
def serial(o):return json.dumps(o,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
def tar_bytes(files):
    buffer=io.BytesIO()
    with tarfile.open(fileobj=buffer,mode="w",format=tarfile.USTAR_FORMAT) as t:
        for name,data in sorted(files.items()):
            if name not in {"base.txt","estado.txt",".wh.base.txt"}:raise ValueError("miembro fuera de fixture")
            i=tarfile.TarInfo(name);i.size=len(data);i.mtime=0;i.uid=i.gid=10001;i.mode=0o644
            t.addfile(i,io.BytesIO(data))
    return buffer.getvalue()
def descriptor(media,b):return {"mediaType":media,"digest":digest(b),"size":len(b)}
def build():
    raw=tar_bytes({"base.txt":b"artefacto de aula\n"})
    compressed=gzip.compress(raw,mtime=0)
    config=serial({"architecture":"amd64","os":"linux","config":{"User":"10001:10001","WorkingDir":"/","Cmd":["/no-executable-aula"]},
                   "rootfs":{"type":"layers","diff_ids":[digest(raw)]}})
    blobs={}
    def put(media,b):
        d=descriptor(media,b);blobs[d["digest"]]=b;return d
    layer=put(LAYER,compressed);cfg=put(CONFIG,config)
    manifest=put(MANIFEST,serial({"schemaVersion":2,"mediaType":MANIFEST,"config":cfg,"layers":[layer]}))
    manifest["platform"]={"os":"linux","architecture":"amd64"}
    index=serial({"schemaVersion":2,"mediaType":INDEX,"manifests":[manifest]})
    return index,blobs
def read(desc,blobs,media):
    if desc.get("mediaType")!=media:raise ValueError("media")
    b=blobs.get(desc.get("digest"))
    if not isinstance(b,bytes) or len(b)>65536 or len(b)!=desc.get("size") or digest(b)!=desc.get("digest"):raise ValueError("descriptor")
    return b
def inflate(b):
    if len(b)>65536:raise ValueError("comprimido")
    with gzip.GzipFile(fileobj=io.BytesIO(b)) as f:
        result=f.read(65537)
    if len(result)>65536:raise ValueError("cuota datos")
    return result
def verify(index,blobs):
    if len(index)>65536 or len(blobs)!=3:raise ValueError("cuota")
    idx=json.loads(index)
    if idx.get("schemaVersion")!=2 or idx.get("mediaType")!=INDEX or len(idx["manifests"])!=1:raise ValueError("index")
    desc=idx["manifests"][0]
    m=json.loads(read(desc,blobs,MANIFEST))
    if m.get("schemaVersion")!=2 or m.get("mediaType")!=MANIFEST or len(m["layers"])!=1:raise ValueError("manifest")
    c=json.loads(read(m["config"],blobs,CONFIG))
    if {"os":c["os"],"architecture":c["architecture"]}!=desc.get("platform"):raise ValueError("plataforma")
    ids=[digest(inflate(read(d,blobs,LAYER))) for d in m["layers"]]
    if c["rootfs"]!={"type":"layers","diff_ids":ids}:raise ValueError("diff_ids")
    return {"manifest":desc["digest"],"diff_id":ids[0],"user":c["config"]["User"],"blobs":len(blobs)}
def layout_demo():
    index,blobs=build()
    with tempfile.TemporaryDirectory() as t:
        root=Path(t); (root/"blobs"/"sha256").mkdir(parents=True)
        (root/"oci-layout").write_bytes(serial({"imageLayoutVersion":"1.0.0"}))
        (root/"index.json").write_bytes(index)
        for key,value in blobs.items(): (root/"blobs"/"sha256"/key.split(":")[1]).write_bytes(value)
        loaded={"sha256:"+p.name:p.read_bytes() for p in (root/"blobs"/"sha256").iterdir()}
        reread=verify((root/"index.json").read_bytes(),loaded)
        return {"layout":True,"blobs":len(loaded),"digest":reread["manifest"],"no_ejecucion":True}
def demo():
    i,b=build();r=verify(i,b);return {**r,"reproducible":build()==(i,b),"layout":layout_demo()["layout"]}
if __name__=="__main__":print(demo())
