"""Asignación ficticia de obligaciones por servicio, no contrato de proveedor."""
MATRIX={"vps":{"hardware":"proveedor","hipervisor":"proveedor","guest":"cliente","app":"cliente","datos":"cliente","iam":"compartida"},"paas":{"hardware":"proveedor","hipervisor":"proveedor","guest":"proveedor","app":"cliente","datos":"cliente","iam":"compartida"},"saas":{"hardware":"proveedor","hipervisor":"proveedor","guest":"proveedor","app":"proveedor","datos":"compartida","iam":"compartida"}}
def owner(model,control):return MATRIX.get(model,{}).get(control,"NO_DEFINIDO")
def demo():return {"guest_vps":owner("vps","guest"),"guest_paas":owner("paas","guest"),"datos":owner("saas","datos"),"backup":owner("vps","backup")}
if __name__=="__main__":print(demo())
