"""Modelo de presupuesto de consulta, no predicción del optimizador."""
def admitir(limite,ids,ventana,concurrentes):
    xs=(limite,ids,ventana,concurrentes)
    if any(type(v) is not int or v<1 for v in xs):return False
    return limite<=100 and ids<=50 and ventana<=31 and concurrentes<=5
def ejemplo():return [admitir(25,10,7,2),admitir(101,10,7,2),admitir(25,10,7,6)]
if __name__=="__main__":print(ejemplo())
