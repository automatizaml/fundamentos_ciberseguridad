"""JSONL acotado; separa error de dato de escasez de datos."""
import json
def parse(lines,max_bytes=8192):
    if max_bytes<1: raise ValueError("limit")
    good=[]; bad=[]
    for n,line in enumerate(lines,1):
        try:
            if len(line.encode("utf-8"))>max_bytes: raise ValueError("oversize")
            def pairs(items):
                result={}
                for k,v in items:
                    if k in result: raise ValueError("duplicate key")
                    result[k]=v
                return result
            def invalid(x): raise ValueError("nonfinite")
            item=json.loads(line,object_pairs_hook=pairs,parse_constant=invalid)
            if not isinstance(item,dict): raise ValueError("object required")
            good.append((n,item))
        except (ValueError,UnicodeError,RecursionError) as exc:
            bad.append((n,type(exc).__name__))
    return good,bad
