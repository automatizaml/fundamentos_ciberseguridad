"""Minimiza expediente de triage con lista positiva de campos ficticios."""
FIELDS={"id","source","category","outcome","time","asset_ref","tenant_ref"}
def project(row):
    if not FIELDS<=set(row):raise ValueError("missing")
    return {k:row[k] for k in sorted(FIELDS)}
def demo():
    r=dict(id="a1",source="fixture",category="access",outcome="denied",time=100,asset_ref="h1",tenant_ref="ta",document="contenido artificial",subject="identidad ficticia")
    x=project(r);return {"fields":list(x),"document_excluded":"document" not in x,"subject_excluded":"subject" not in x}
if __name__=="__main__":print(demo())
