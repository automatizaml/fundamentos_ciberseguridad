"""Orden topológico determinista, ciclos rechazados."""
def phases(deps):
    if any(d not in deps for xs in deps.values() for d in xs): raise ValueError("unknown dependency")
    pending={k:set(v) for k,v in deps.items()}; done=[]; layers=[]
    while pending:
        layer=sorted(k for k,v in pending.items() if v<=set(done))
        if not layer: raise ValueError("cycle")
        layers.append(layer); done+=layer
        for k in layer: del pending[k]
    return layers
def affected(deps,asset):
    if asset not in deps: raise ValueError("asset")
    phases(deps); result={asset}
    while True:
        newer=result|{k for k,v in deps.items() if set(v)&result}
        if newer==result: return sorted(result-{asset})
        result=newer
