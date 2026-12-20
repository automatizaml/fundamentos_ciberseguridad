"""Objetos de aula para expresiones evaluables; sin accesos a sistemas reales."""
from dataclasses import replace
from datetime import timedelta
import identidad as i, observaciones as o, direcciones as d, servicios as sv
import dns_fixture as dns, publicaciones as p, capas as ca, cloud as cl
import proxy as px, certificados as ct, identidades as ii, software as sw
import dependencias as dp, deriva as dr, metricas as me, integrador as it
a=i.ejemplo()
obs=o.ejemplo()
t=o.T0
snap1,snap2=dr.ejemplo()
reg=dns.ejemplo()
bind=d.Bind("N1","127.0.0.1",8080,"tcp")
pub=p.Publicacion("H1","api","tcp","127.0.0.1",8080,80)
cap=ca.ejemplo()
rules=[cl.Regla("R1","gestion","tcp",22,22)]
route=px.Ruta("R1","portal.lab.test","/estado","GET","api","publica-sim",True)
cert=ct.ejemplo()
perm=[ii.Permiso("svc","archivo","leer")]
comp,edges=sw.ejemplo()
nodes=[dp.Nodo("a","equipo",True),dp.Nodo("b","equipo",False),dp.Nodo("c","equipo",True)]
deps=[("a","b"),("c","a")]
