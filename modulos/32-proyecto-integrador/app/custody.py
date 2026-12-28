"""Custodia dual S3, sólo endpoints loopback del laboratorio, sin SDK implícito ni AWS real."""
from datetime import datetime,timezone,timedelta
import base64
import hashlib
import hmac
import re
from .archive_tiers import MAX_BLOB,hexstr,require,ArchiveError,strict_json
from .history_schema import TENANTS

ENDPOINTS=("http://127.0.0.1:59001","http://127.0.0.1:59002")
MIN_TTL=60
MAX_TTL=8*86400 # default de laboratorio entre 1 y 7 días
class Unavailable(OSError):pass
class Absent(ArchiveError):pass

def identity(namespace):
    require(hexstr(namespace,32),"CUSTODY_NAMESPACE")
    return "dual-s3:"+namespace
def object_key(t,b):
    require(t in TENANTS and hexstr(b,64),"OBJECT_SCOPE")
    return t+"/"+b+".enc"
def namespace_valid(x):return isinstance(x,str) and re.fullmatch(r"dual-s3:[a-f0-9]{32}",x) is not None
def equal(a,b):return hmac.compare_digest(a,b)

class S3Store:
    """Cliente explícito. Sólo tráfico sin TLS dentro del loopback aislado sintético.
    Credenciales y endpoint se inyectan; no se usa la cadena ambiental de AWS."""
    def __init__(self,client,bucket,write=False,clock=None):
        self.client,self.bucket,self.write=client,bucket,write
        self.clock=clock or (lambda:datetime.now(timezone.utc))
    def call(self,action,**kwargs):
        # Importación tardía: el camino histórico local no necesita boto3.
        from botocore.exceptions import (ClientError,EndpointConnectionError,ConnectionClosedError,
              ConnectTimeoutError,ReadTimeoutError,HTTPClientError)
        try:return getattr(self.client,action)(Bucket=self.bucket,**kwargs)
        except (EndpointConnectionError,ConnectionClosedError,ConnectTimeoutError,ReadTimeoutError,HTTPClientError) as exc:
            raise Unavailable("S3_TRANSPORT") from None
        except ClientError as e:
            status=e.response.get("ResponseMetadata",{}).get("HTTPStatusCode")
            code=e.response.get("Error",{}).get("Code")
            if status==404 and code in ("404","NoSuchKey","NotFound"):raise Absent("S3_OBJECT_MISSING") from None
            if status in (409,412) and action=="put_object":return None # recuperar ganador
            if status in (408,429,500,502,503,504):raise Unavailable("S3_UNAVAILABLE") from None
            raise ArchiveError("S3_REJECTED") from None
    def get(self,t,b):return self.observe(t,b)[0]
    def observe(self,t,b,version_id=None):
        """Read and attest the exact returned version; optional pinned version retrieval."""
        name=object_key(t,b)
        args={"Key":name}
        if version_id is not None:
            require(isinstance(version_id,str) and 1<=len(version_id)<=1024 and version_id!="null","S3_VERSION")
            args["VersionId"]=version_id
        r=self.call("get_object",**args)
        body=r["Body"]
        try:
            n=r["ContentLength"];version=r.get("VersionId")
            require(type(n) is int and 35<=n<=MAX_BLOB,"S3_OBJECT_BOUND")
            require(isinstance(version,str) and 1<=len(version)<=1024 and version!="null","S3_VERSION")
            require(version_id is None or version==version_id,"S3_VERSION_MISMATCH")
            # La retención se consulta por versión, no por nombre lógico.
            retention=self.call("get_object_retention",Key=name,VersionId=version).get("Retention",{})
            until=retention.get("RetainUntilDate");now=self.clock()
            require(retention.get("Mode")=="COMPLIANCE" and isinstance(until,datetime) and until.tzinfo is not None
                    and MIN_TTL<=(until-now).total_seconds()<=MAX_TTL,"S3_LOCK_WINDOW")
            # Limitar lectura incluso si la cabecera es falsa. Cerrar socket siempre.
            blob=body.read(MAX_BLOB+1)
            require(isinstance(blob,bytes) and len(blob)==n,"S3_BODY_LENGTH")
            from .crypto import sha
            return blob,{"version_id":version,"retain_until":int(until.timestamp()),"sha256":sha(blob),"bytes":n}
        except ArchiveError:raise
        except OSError:raise Unavailable("S3_READ") from None
        except Exception as exc:
            from botocore.exceptions import ReadTimeoutError,ResponseStreamingError,IncompleteReadError
            if isinstance(exc,(ReadTimeoutError,ResponseStreamingError)):raise Unavailable("S3_READ") from None
            if isinstance(exc,IncompleteReadError):raise ArchiveError("S3_BODY_LENGTH") from None
            raise
        finally:body.close()
    def put_once(self,t,b,blob):
        require(self.write,"S3_READ_ONLY")
        require(isinstance(blob,bytes) and 35<=len(blob)<=MAX_BLOB,"S3_OBJECT_BOUND")
        name=object_key(t,b)
        # No HEAD-then-PUT: la precondición debe ejecutarse en el servidor.
        # Retención COMPLIANCE por defecto del bucket; no conceder PutObjectRetention.
        try:self.call("put_object",Key=name,Body=blob,IfNoneMatch="*",ContentType="application/octet-stream",ContentMD5=base64.b64encode(hashlib.md5(blob,usedforsecurity=False).digest()).decode("ascii"))
        except Unavailable:
            # Resultado ambiguo: si hubo commit, leer la versión ganadora. Si no, HOLD.
            pass
        return self.get(t,b)

class ReplicaStore:
    """Dos copias obligatorias para confirmar. Una copia sólo para lectura degradada por transporte."""
    def __init__(self,namespace,primary,secondary,write=False,strict=False):
        self.binding=identity(namespace);self.namespace=namespace
        require(primary is not secondary,"CUSTODY_DISTINCT")
        self.primary,self.secondary,self.write,self.strict=primary,secondary,write,strict
    def strict_view(self):
        return ReplicaStore(self.namespace,self.primary,self.secondary,False,True)
    def put_once(self,t,b,blob):
        require(self.write,"CUSTODY_READ_ONLY")
        first=self.primary.put_once(t,b,blob)
        second=self.secondary.put_once(t,b,first)
        require(equal(first,second),"CUSTODY_DIVERGED")
        return first
    def get(self,t,b):
        first=second=None
        try:first=self.primary.get(t,b)
        except Unavailable:
            if self.strict:raise
        try:second=self.secondary.get(t,b)
        except Unavailable:
            if self.strict or first is None:raise
        if first is not None and second is not None:require(equal(first,second),"CUSTODY_DIVERGED")
        result=first if first is not None else second
        if result is None:raise Unavailable("CUSTODY_UNAVAILABLE")
        return result

def load_config(raw,write=False):
    import boto3
    from botocore.config import Config
    x=strict_json(raw)
    require(isinstance(x,dict) and set(x)=={"namespace","stores"} and hexstr(x["namespace"],32)
            and isinstance(x["stores"],list) and len(x["stores"])==2,"CUSTODY_CONFIG")
    ns=x["namespace"];clients=[];creds=[]
    for i,record in enumerate(x["stores"]):
        require(isinstance(record,dict) and set(record)=={"endpoint","bucket","access","secret"} and record["endpoint"]==ENDPOINTS[i]
                and record["bucket"]=="lab32-"+ns+"-"+("a","b")[i],"CUSTODY_ENDPOINT")
        access,secret=record["access"],record["secret"]
        require(isinstance(access,str) and re.fullmatch(r"lab32-[a-f0-9]{24}",access) is not None
                and isinstance(secret,str) and hexstr(secret,64),"CUSTODY_CREDENTIAL")
        creds.append((access,secret))
        client=boto3.client("s3",endpoint_url=record["endpoint"],region_name="us-east-1",
            aws_access_key_id=access,aws_secret_access_key=secret,
            config=Config(signature_version="s3v4",s3={"addressing_style":"path"},connect_timeout=1,read_timeout=3,
                          retries={"total_max_attempts":1},proxies={},request_checksum_calculation="when_required",
                          response_checksum_validation="when_required"))
        clients.append(S3Store(client,record["bucket"],write))
    require(creds[0][0]!=creds[1][0] and creds[0][1]!=creds[1][1],"CUSTODY_CREDENTIAL_REUSE")
    return ReplicaStore(ns,*clients,write=write)
