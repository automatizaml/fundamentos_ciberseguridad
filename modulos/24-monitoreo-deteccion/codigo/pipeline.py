"""Integra contrato, minimización, deduplicación, SQLite y regla local."""
import secrets,json,tempfile
from pathlib import Path
from evento import BASE,validate
from redaccion import minimize
from dedup import Dedup
from spool import Queue
from sigma import load,matches,RULE
def process(events):
    key=secrets.token_bytes(32);d=Dedup();rule=load(RULE);states=[];alerts=0
    with tempfile.TemporaryDirectory() as p:
        q=Queue(Path(p)/"q.db",10)
        try:
            for e in events:
                try:validate(e)
                except (ValueError,TypeError):states.append("INVALID");continue
                s=d.add(e["source"],e["event_id"],e)
                if s!="NEW":states.append(s);continue
                status=q.put(e["source"]+":"+e["event_id"],json.dumps(minimize(e,key),sort_keys=True))
                states.append(status)
                if status=="ACCEPT" and matches(rule,e):alerts+=1
            pending=q.pending()
            return {"states":states,"alerts":alerts,"queued":len(pending),"minimized":all("actor" not in json.loads(v) and "tenant" not in json.loads(v) for _,v in pending)}
        finally:q.close()
def demo():return process([BASE,BASE,BASE|{"outcome":"success"},BASE|{"event_id":"evt-2","outcome":"success"},BASE|{"unexpected":1}])
if __name__=="__main__":print(demo())
