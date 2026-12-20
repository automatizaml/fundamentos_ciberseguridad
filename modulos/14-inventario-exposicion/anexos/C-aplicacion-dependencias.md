# C — Aplicación, software, continuidad e integración

[Volver al módulo](../README.md)

Desde la raíz del módulo, solo objetos sintéticos. Inicia `PYTHONPATH=codigo python3 -Bi anexos/preparacion.py` y pega una expresión por vez. Las salidas se obtuvieron con Python 3.12; son resultados de este modelo, no de infraestructura real. Los identificadores y dominios son ficticios.

## Rutas

| Expresión | Resultado verificado | Lectura |
|---|---|---|
| `px.revisar([route],{'api'})` | `{'R1': []}` | Ruta inventariada |
| `px.revisar([route],set())` | `{'R1': ['servicio_no_inventariado']}` | Servicio ausente |
| `px.revisar([replace(route,zona='gestion',autenticacion_declarada=False)],{'api'})` | `{'R1': ['autenticacion_no_declarada']}` | Falta declarar autenticación |
| `px.revisar([replace(route,zona='gestion')],{'api'})` | `{'R1': []}` | Declaración presente |
| `px.demo()` | `{'R1': [], 'R2': ['servicio_no_inventariado', 'autenticacion_no_declarada']}` | Dos rutas de aula |
| `route.metodo` | `'GET'` | Método declarado |
| `route.prefijo` | `'/estado'` | Prefijo declarado |
| `route.host` | `'portal.lab.test'` | Host de aula |

## Certificados

| Expresión | Resultado verificado | Lectura |
|---|---|---|
| `ct.revisar(cert,'portal.lab.test',t+timedelta(days=-6),30)` | `'aun_no_vigente'` | Corte relativo -6; aviso 30 días |
| `ct.revisar(cert,'portal.lab.test',t+timedelta(days=-5),30)` | `'renovacion_proxima'` | Corte relativo -5; aviso 30 días |
| `ct.revisar(cert,'portal.lab.test',t+timedelta(days=0),30)` | `'renovacion_proxima'` | Corte relativo 0; aviso 30 días |
| `ct.revisar(cert,'portal.lab.test',t+timedelta(days=0),5)` | `'vigencia_metadata_ok'` | Corte relativo 0; aviso 5 días |
| `ct.revisar(cert,'portal.lab.test',t+timedelta(days=0),10)` | `'renovacion_proxima'` | Corte relativo 0; aviso 10 días |
| `ct.revisar(cert,'portal.lab.test',t+timedelta(days=5),5)` | `'renovacion_proxima'` | Corte relativo 5; aviso 5 días |
| `ct.revisar(cert,'portal.lab.test',t+timedelta(days=9),1)` | `'renovacion_proxima'` | Corte relativo 9; aviso 1 días |
| `ct.revisar(cert,'portal.lab.test',t+timedelta(days=10),30)` | `'renovacion_proxima'` | Corte relativo 10; aviso 30 días |
| `ct.revisar(cert,'portal.lab.test',t+timedelta(days=11),30)` | `'vencido'` | Corte relativo 11; aviso 30 días |
| `ct.revisar(cert,'api.lab.test',t)` | `'nombre_no_inventariado'` | SAN distinto |
| `ct.revisar(replace(cert,evidencia=''),'portal.lab.test',t)` | `'sin_evidencia'` | Falta evidencia |
| `(cert.hasta-t).days` | `10` | Días restantes en metadata |
| `cert.san` | `('portal.lab.test',)` | Nombres exactos inventariados |

## Permisos

| Expresión | Resultado verificado | Lectura |
|---|---|---|
| `ii.comparar(perm,perm,True)['coinciden']` | `(Permiso(identidad='svc', recurso='archivo', accion='leer'),)` | Igualdad |
| `ii.comparar(perm,[],True)['ausentes']` | `(Permiso(identidad='svc', recurso='archivo', accion='leer'),)` | Ausencia con cobertura |
| `ii.comparar(perm,[],False)['ausentes']` | `None` | Ausencia indeterminada |
| `ii.comparar(perm,perm+[ii.Permiso('svc','archivo','borrar')],True)['adicionales']` | `(Permiso(identidad='svc', recurso='archivo', accion='borrar'),)` | Diferencia positiva |
| `ii.comparar(perm,perm,False)['completo']` | `False` | Cobertura declarada |
| `ii.comparar([],perm,True)['adicionales']` | `(Permiso(identidad='svc', recurso='archivo', accion='leer'),)` | Permiso no planificado |

## Software

| Expresión | Resultado verificado | Lectura |
|---|---|---|
| `sw.revisar(comp,edges)['componentes']` | `2` | Total componentes |
| `sw.revisar(comp,edges)['version_conocida']` | `1` | Versiones conocidas |
| `sw.revisar(comp,edges)['sin_version']` | `['C2']` | Referencias sin versión |
| `sw.revisar(comp,edges)['directos']` | `1` | Dependientes directos |
| `sw.revisar(comp,edges)['aristas']` | `1` | Aristas |
| `sw.referencia_imagen('lab/app:1.0')` | `'sin_digest_explicito'` | Tag no fija contenido |
| `sw.referencia_imagen('lab/app@sha256:'+'a'*64)` | `'digest_explicito'` | Digest explícito sintético |
| `sw.revisar(comp,[])['aristas']` | `0` | Inventario sin aristas |
| `sw.revisar([replace(c,version='1.0') for c in comp],edges)['sin_version']` | `[]` | Metadatos completos en ejemplo |
| `comp[0].ecosistema` | `'pypi'` | Ecosistema declarado |

## Continuidad

| Expresión | Resultado verificado | Lectura |
|---|---|---|
| `dp.impacto(nodes,deps,'a')['consumidores']` | `('c',)` | Cambio en a, consumidores |
| `dp.impacto(nodes,deps,'a')['esenciales']` | `('c',)` | Cambio en a, esenciales |
| `dp.impacto(nodes,deps,'a')['dueños']` | `('equipo',)` | Cambio en a, dueños |
| `dp.impacto(nodes,deps,'b')['consumidores']` | `('a', 'c')` | Cambio en b, consumidores |
| `dp.impacto(nodes,deps,'b')['esenciales']` | `('a', 'c')` | Cambio en b, esenciales |
| `dp.impacto(nodes,deps,'b')['dueños']` | `('equipo',)` | Cambio en b, dueños |
| `dp.impacto(nodes,deps,'c')['consumidores']` | `()` | Cambio en c, consumidores |
| `dp.impacto(nodes,deps,'c')['esenciales']` | `()` | Cambio en c, esenciales |
| `dp.impacto(nodes,deps,'c')['dueños']` | `()` | Cambio en c, dueños |
| `dp.impacto(nodes,[],'b')['consumidores']` | `()` | Sin aristas en modelo |
| `dp.impacto(nodes,[('a','b'),('b','a')],'b')['consumidores']` | `('a',)` | Ciclo sin repetición |
| `len(deps)` | `2` | Dependencias declaradas |

## Caso integrador

| Expresión | Resultado verificado | Lectura |
|---|---|---|
| `it.ejecutar()['alcance_modelado']` | `'desconocido'` | Estado de capas |
| `it.ejecutar()['cubiertos']` | `1` | Cubiertos conformes y vigentes |
| `it.ejecutar()['discrepancias']` | `(('VM1', 'APP', 'api'),)` | Discrepancias |
| `it.ejecutar()['sin_observacion']` | `(('VM2', 'DB', 'bd'),)` | No observado |
| `it.ejecutar()['universo']` | `3` | Total esperado |
| `it.ejecutar()['deriva']['cambiados']` | `(('VM1', 'APP', 'api'),)` | Cambio |
| `it.ejecutar()['deriva']['iguales']` | `(('VM1', 'HOST', 'proxy'),)` | Igual |
| `it.ejecutar()['deriva']['actual_desconocido']` | `(('VM2', 'DB', 'bd'),)` | Falta observación |
| `it.ejecutar()['cubiertos']/it.ejecutar()['universo']` | `0.3333333333333333` | Proporción |
| `it.ejecutar()==it.ejecutar()` | `True` | Reproducibilidad del fixture |

**59 expresiones evaluadas.**
