"""Cálculo IPv4 de fragmentos sin opciones y presupuesto MTU, exclusivamente offline."""


def presupuesto(mtu,ip_header,transporte,extra=0):
    if any(type(x) is not int or x<0 for x in (mtu,ip_header,transporte,extra)):
        raise ValueError("tamaños")
    if ip_header not in (20,40) or transporte<8 or mtu<ip_header+transporte+extra:
        raise ValueError("encabezados fuera del modelo")
    return mtu-ip_header-transporte-extra


def fragmentos(payload,mtu,df=False):
    if type(payload) is not int or not 1<=payload<=65515 or type(mtu) is not int or not 68<=mtu<=65535 or type(df) is not bool:
        raise ValueError("rango")
    if 20+payload<=mtu: return [{"offset8":0,"datos":payload,"total":20+payload,"mf":False}]
    if df: return None
    bloque=((mtu-20)//8)*8;offset=0;res=[]
    while offset<payload:
        n=min(bloque,payload-offset) if payload-offset>mtu-20 else payload-offset
        res.append({"offset8":offset//8,"datos":n,"total":20+n,"mf":offset+n<payload})
        offset+=n
    return res


if __name__=="__main__":
    print("MSS IPv4, MTU 1400:",presupuesto(1400,20,20))
    print("UDP IPv6, MTU 1400:",presupuesto(1400,40,8))
    print(fragmentos(3000,1400));print("DF",fragmentos(3000,1400,True))
