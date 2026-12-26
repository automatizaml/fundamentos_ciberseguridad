"""Estimaciones decimales de almacenamiento y retención."""
def budget(eps,bytes_event,days,index_factor,replicas,headroom):
    if min(eps,bytes_event,days)<0 or index_factor<=0 or not isinstance(replicas,int) or replicas<0 or not 0<=headroom<1:
        raise ValueError("invalid assumption")
    raw=eps*bytes_event*86400*days
    indexed=raw*index_factor*(1+replicas)
    return {"raw_gb":raw/1e9,"indexed_gb":indexed/1e9,"provisioned_gb":indexed/(1-headroom)/1e9}
