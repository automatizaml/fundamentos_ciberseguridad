"""Métricas de detección por episodio, missing truth separado."""
def metrics(rows):
    tp=fp=tn=fn=unknown=0
    ids=set()
    for id,truth,pred in rows:
        if id in ids or truth not in (True,False,None) or type(pred)!=bool:raise ValueError("schema")
        ids.add(id)
        if truth is None:unknown+=1;continue
        if truth and pred:tp+=1
        elif truth:fn+=1
        elif pred:fp+=1
        else:tn+=1
    div=lambda x,y:x/y if y else None
    return dict(tp=tp,fp=fp,tn=tn,fn=fn,unknown=unknown,precision=div(tp,tp+fp),recall=div(tp,tp+fn))
def demo():return metrics([("1",True,True),("2",False,True),("3",True,False),("4",False,False),("5",None,True)])
if __name__=="__main__":print(demo())
