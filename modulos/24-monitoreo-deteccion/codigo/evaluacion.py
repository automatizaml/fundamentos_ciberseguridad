"""Matriz de confusión y prevalencia; no entrenamiento ni datos reales."""
def metrics(truth,pred):
    if len(truth)!=len(pred) or any(type(x)!=bool for x in truth+pred):raise ValueError("dominio")
    tp=sum(t and p for t,p in zip(truth,pred));fp=sum(not t and p for t,p in zip(truth,pred));fn=sum(t and not p for t,p in zip(truth,pred));tn=len(truth)-tp-fp-fn
    div=lambda a,b:a/b if b else None
    return {"tp":tp,"fp":fp,"fn":fn,"tn":tn,"precision":div(tp,tp+fp),"recall":div(tp,tp+fn),"fpr":div(fp,fp+tn)}
def demo():return metrics([True,True,False,False,False],[True,False,True,False,False])
if __name__=="__main__":print(demo())
