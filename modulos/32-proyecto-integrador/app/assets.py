"""Inventario de aula y recepción push. El servidor jamás ordena ejecutar comandos."""
import hmac
import json
import re
import secrets
from .crypto import mac,canonical,sha
from .service import deny,new_id
from .mfa import require_identity_mfa
from .telemetry import Telemetry,PERIOD,HISTORY,CLOCK_SKEW,classify

AGENT_PATTERN=re.compile(r"lab32a_[A-Za-z0-9_-]{43}")

def digest(keys,value):
    return mac(bytes.fromhex(keys["limiter"]),["agent-credential-v1",value])

class Assets:
    def __init__(self,s): self.s=s
    def manager(self,c,token,write=False):
        a=self.s.actor(c,token,write)
        if a["role"]!="manager": deny(403,"forbidden")
        if write: require_identity_mfa(self.s,c,a)
        return a
    def asset(self,c,tenant,aid):
        row=c.one("SELECT id,label,enabled,revision,created,sample_index FROM assets WHERE tenant=? AND id=?",(tenant,aid))
        if not row: deny(404,"not_found")
        return row
    def issue(self,c,t,aid):
        secret="lab32a_"+secrets.token_urlsafe(32);gen=new_id()
        c.execute("DELETE FROM agent_credentials WHERE tenant=? AND asset=?",(t,aid))
        c.execute("INSERT INTO agent_credentials(token_hash,tenant,asset,generation) VALUES(?,?,?,?)",
                  (digest(self.s.keys,secret),t,aid,gen))
        return secret,gen
    def create(self,token,label):
        s=self.s
        if not isinstance(label,str) or not 1<=len(label)<=60 or label!=label.strip() or not label.isprintable():
            deny(422,"invalid_request")
        with s.db.tx(True) as c:
            a=self.manager(c,token,True);t=a["tenant"]
            if c.one("SELECT count(*) AS n FROM assets WHERE tenant=?",(t,))["n"]>=s.policy.tenant_asset_limit:
                deny(409,"asset_limit")
            if c.one("SELECT id FROM assets WHERE tenant=? AND label=?",(t,label)): deny(409,"asset_exists")
            aid=new_id()
            c.execute("INSERT INTO assets(tenant,id,label,enabled,revision,created) VALUES(?,?,?,1,1,?)",
                (t,aid,label,s.now()))
            key,gen=self.issue(c,t,aid)
            s.audit(c,t,a["uid"],"asset_created",aid)
            return {"id":aid,"label":label,"revision":1,"agent_token":key,"generation":gen}
    def change(self,token,aid,expected,rotate):
        s=self.s
        with s.db.tx(True) as c:
            a=self.manager(c,token,True);t=a["tenant"]
            row=self.asset(c,t,aid)
            if row["revision"]!=expected: deny(409,"stale_asset")
            if not rotate and not row["enabled"]: return {"revision":expected,"enabled":False,"changed":False}
            cur=c.execute("UPDATE assets SET enabled=?,revision=revision+1 WHERE tenant=? AND id=? AND revision=?",
                            (int(rotate),t,aid,expected))
            if cur.rowcount!=1: deny(409,"stale_asset")
            result={"revision":expected+1,"enabled":rotate,"changed":True}
            if rotate:
                key,gen=self.issue(c,t,aid);result.update(agent_token=key,generation=gen)
            else: c.execute("DELETE FROM agent_credentials WHERE tenant=? AND asset=?",(t,aid))
            s.audit(c,t,a["uid"],"asset_rotated" if rotate else "asset_disabled",aid)
            from .soc import reconcile_asset
            reconcile_asset(s,c,t,aid)
            from .siem import reconcile
            reconcile(s,c,t,aid)
            return result
    def latest(self,c,t,row):
        cred=c.one("SELECT generation,last_received,last_seq FROM agent_credentials WHERE tenant=? AND asset=?",
                   (t,row["id"]))
        payload=None
        if cred and cred["last_seq"]>0:
            rec=c.one("SELECT payload FROM agent_samples WHERE tenant=? AND asset=? AND sample_no=?",
                (t,row["id"],row["sample_index"]))
            if rec: payload=json.loads(rec["payload"])
        received=cred["last_received"] if cred else 0
        state,alerts=classify(row["enabled"],received,payload,self.s.now())
        return {**dict(row),"last_received":received or None,"state":state,"latest":payload,"findings":alerts}
    def listing(self,token):
        s=self.s
        with s.db.tx() as c:
            a=self.manager(c,token);t=a["tenant"]
            rows=c.all("SELECT id,label,enabled,revision,created,sample_index FROM assets WHERE tenant=? ORDER BY label,id LIMIT 40",(t,))
            return {"assets":[self.latest(c,t,r) for r in rows],"limit":s.policy.tenant_asset_limit,"retention":HISTORY,
                    "poll_min_seconds":PERIOD}
    def detail(self,token,aid):
        s=self.s
        with s.db.tx() as c:
            a=self.manager(c,token);t=a["tenant"];r=self.asset(c,t,aid)
            rows=c.all("SELECT sample_no,generation,sequence,received,payload FROM agent_samples WHERE tenant=? AND asset=? ORDER BY sample_no DESC LIMIT 48",(t,aid))
            return {"asset":self.latest(c,t,r),"samples":[{**dict(x),"payload":json.loads(x["payload"])} for x in rows]}
    def heartbeat(self,raw,body:Telemetry):
        s=self.s
        if not isinstance(raw,str) or not AGENT_PATTERN.fullmatch(raw): deny(401,"invalid_agent")
        hashed=digest(s.keys,raw)
        payload=body.model_dump(mode="json");canonical_body=canonical(payload);body_hash=sha(canonical_body)
        with s.db.tx(True) as c:
            s.ready(c)
            row=c.one("SELECT tenant,asset FROM agent_credentials WHERE token_hash=?",(hashed,))
            if not row: deny(401,"invalid_agent")
            # Credential authentication precedes tenant context; revalidate after tenant lock.
            t=row["tenant"];aid=row["asset"];c.tenant(t,True)
            cred=c.one("SELECT generation,last_seq,last_digest,last_received FROM agent_credentials WHERE token_hash=? AND tenant=? AND asset=?",(hashed,t,aid))
            asset=c.one("SELECT enabled,sample_index FROM assets WHERE tenant=? AND id=?",(t,aid))
            if not cred or not asset or not asset["enabled"]: deny(401,"invalid_agent")
            seq=body.sequence;now=s.now()
            if seq==cred["last_seq"] and hmac.compare_digest(body_hash,cred["last_digest"]):
                return {"sequence":seq,"duplicate":True,"received":cred["last_received"]}
            if seq!=cred["last_seq"]+1: deny(409,"agent_sequence")
            if abs(now-body.observed_at)>CLOCK_SKEW: deny(422,"agent_clock")
            if cred["last_seq"]>0 and now-cred["last_received"]<PERIOD: deny(429,"agent_rate")
            index=asset["sample_index"]+1;generation=cred["generation"]
            c.execute("INSERT INTO agent_samples VALUES(?,?,?,?,?,?,?)",(t,aid,index,generation,seq,now,canonical_body.decode("utf-8")))
            c.execute("UPDATE assets SET sample_index=? WHERE tenant=? AND id=?",(index,t,aid))
            c.execute("""UPDATE agent_credentials SET last_seq=?,last_digest=?,last_received=?
                         WHERE token_hash=? AND tenant=? AND asset=?""",(seq,body_hash,now,hashed,t,aid))
            c.execute("DELETE FROM agent_samples WHERE tenant=? AND asset=? AND sample_no<=?",(t,aid,index-HISTORY))
            # Heartbeat history is bounded. Do NOT grow the chain at every polling interval.
            # First accepted sample on each credential only.
            if seq==1: s.audit(c,t,"agent:"+aid,"agent_first_heartbeat",aid)
            from .soc import reconcile_asset
            reconcile_asset(s,c,t,aid)
            return {"sequence":seq,"duplicate":False,"received":now}
