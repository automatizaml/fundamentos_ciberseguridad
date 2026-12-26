"""Paginación de respuesta TAXII simulada, cursor acotado, no cliente HTTP."""
def collect(pages,limit=10):
    if limit<1:raise ValueError("limit")
    cursor="start";seen=set();out={}
    for _ in range(limit):
        if cursor in seen or cursor not in pages:raise ValueError("cursor")
        seen.add(cursor);p=pages[cursor]
        if type(p.get("more"))!=bool:raise ValueError("schema")
        for x in p["objects"]:
            k=(x["id"],x["modified"])
            if k in out and out[k]!=x:raise ValueError("conflict")
            out[k]=x.copy()
        if not p["more"]:return list(out.values())
        cursor=p.get("next")
        if not cursor:raise ValueError("next")
    raise ValueError("limit")
O=dict(id="indicator-a",modified="t1",value="fixture")
PAGES={"start":{"objects":[O],"more":True,"next":"p2"},"p2":{"objects":[O,O|{"modified":"t2","value":"fixture-revised"}],"more":False}}
def demo():return {"versions":len(collect(PAGES)),"last":collect(PAGES)[-1]["modified"]}
if __name__=="__main__":print(demo())
