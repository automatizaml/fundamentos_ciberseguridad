"""Formato enriquecido por bloques tipados; no sanitizador HTML general."""
from html import escape
TAGS={"parrafo":"p","fuerte":"strong","enfasis":"em"}
def render(bloques):
    if type(bloques) is not list or not 1<=len(bloques)<=8:raise ValueError("bloques")
    out=[]
    for b in bloques:
        if type(b) is not dict or set(b)!={"tipo","texto"} or not isinstance(b["tipo"],str) or b["tipo"] not in TAGS or not isinstance(b["texto"],str) or not 1<=len(b["texto"])<=120:raise ValueError("bloque")
        tag=TAGS[b["tipo"]];out.append(f"<{tag}>{escape(b['texto'],quote=True)}</{tag}>")
    return "".join(out)
def ejemplo():return render([{"tipo":"fuerte","texto":"Contrato A & B"},{"tipo":"parrafo","texto":"<anexo>"}])
if __name__=="__main__":print(ejemplo())
