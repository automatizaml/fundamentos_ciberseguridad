"""Contrato de cuotas de aula, no genera carga ni hace rate limiting real."""
def admitir(bytes_,archivos,ms,solicitudes):
    xs=(bytes_,archivos,ms,solicitudes)
    if any(type(x) is not int or x<1 for x in xs):return False
    return bytes_<=4096 and archivos<=3 and ms<=1500 and solicitudes<=10
def ejemplo():return {"borde":admitir(4096,3,1500,10),"bytes":admitir(4097,3,1500,10),"solicitudes":admitir(1,1,1,11)}
if __name__=="__main__":print(ejemplo())
