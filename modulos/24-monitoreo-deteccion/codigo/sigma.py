"""Contrato de regla Sigma restringido: selección exacta AND; no conversor SIEM."""
import yaml
def load(text):
    if len(text)>3000:raise ValueError("tamaño")
    d=yaml.safe_load(text)
    if not isinstance(d,dict) or set(d)!={"title","logsource","detection"}:raise ValueError("forma")
    s=d["detection"]
    if not isinstance(s,dict) or set(s)!={"selection","condition"} or s["condition"]!="selection":raise ValueError("subconjunto")
    q=s["selection"]
    if not isinstance(q,dict) or not q or any(k not in {"action","outcome","source"} or not isinstance(v,str) for k,v in q.items()):raise ValueError("selección")
    return q
def matches(rule,event):return all(event.get(k)==v for k,v in rule.items())
RULE="""title: Aula denial
logsource:
  product: aula
detection:
  selection:
    action: document.read
    outcome: denied
  condition: selection
"""
def demo():
    r=load(RULE)
    return {"yes":matches(r,{"action":"document.read","outcome":"denied"}),"no":matches(r,{"action":"document.read","outcome":"success"})}
if __name__=="__main__":print(demo())
