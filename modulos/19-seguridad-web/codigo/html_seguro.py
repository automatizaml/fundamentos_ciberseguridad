"""Salida HTML de contexto fijo. Parser HTML real de Python, no navegador."""
from html import escape
from html.parser import HTMLParser
def render(titulo):
    if not isinstance(titulo,str) or not 1<=len(titulo)<=120:raise ValueError("título")
    return '<p title="'+escape(titulo,quote=True)+'">'+escape(titulo,quote=True)+'</p>'
class Inspector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True);self.tags=[];self.datos=[];self.attrs=[]
    def handle_starttag(self,tag,attrs):self.tags.append(tag);self.attrs.extend(attrs)
    def handle_data(self,s):self.datos.append(s)
def observar(titulo):
    out=render(titulo);p=Inspector();p.feed(out);p.close()
    return {"html":out,"tags":p.tags,"texto":"".join(p.datos),"atributos":p.attrs}
def ejemplo():return observar('Informe <Q1> & "Marco"')
if __name__=="__main__":print(ejemplo())
