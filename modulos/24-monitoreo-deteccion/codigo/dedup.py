"""Idempotencia por identidad fuente+evento y hash canónico; conflicto visible."""
import hashlib,json
class Dedup:
    def __init__(self):self.seen={}
    def add(self,source,eid,payload):
        key=(source,eid);finger=hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(",",":")).encode()).hexdigest()
        if key in self.seen:return "DUPLICATE" if self.seen[key]==finger else "CONFLICT"
        self.seen[key]=finger
        return "NEW"
def demo():
    d=Dedup()
    return [d.add("api","1",{"a":1}),d.add("api","1",{"a":1}),d.add("api","1",{"a":2}),d.add("worker","1",{"a":1})]
if __name__=="__main__":print(demo())
