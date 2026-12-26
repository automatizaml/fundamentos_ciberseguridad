"""Une señales por identidad de sesión y tenant, no sólo IP o cercanía."""
def link(a,b,max_delta=300):
    if max_delta<0:raise ValueError("window")
    if not all(a.get(k) and b.get(k) and a[k]==b[k] for k in ("tenant","session","actor")):return False
    if a.get("source")==b.get("source"):return False
    return 0<=b["t"]-a["t"]<=max_delta
A=dict(tenant="ta",session="s1",actor="a1",source="identity",t=100)
B=dict(tenant="ta",session="s1",actor="a1",source="api",t=120)
def demo():return {"correlated":link(A,B),"other_tenant":link(A,B|{"tenant":"tb"}),"wrong_order":link(B,A),"late":link(A,B|{"t":1000})}
if __name__=="__main__":print(demo())
