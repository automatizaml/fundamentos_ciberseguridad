# Anexo C — Resiliencia, evidencia y cambio

[Índice](../README.md) · [Preparación](preparacion.py)

Ejecutar desde la raíz del módulo: `python3 -B -i anexos/preparacion.py`. Introducir cada expresión de forma independiente. Todos los resultados se evaluaron en Python 3.12.16/SQLite 3.55.0, con fixtures de aula. No hay IO de red, instalación ni datos reales. Las operaciones de cambio afectan exclusivamente objetos nuevos de memoria; los helper cierran las conexiones. En las tablas, ValueError e IntegrityError indican rechazo esperado, observado mediante rechazo().

## Repetición y caché

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `idem.resumen(sol)==idem.resumen(dict(reversed(list(sol.items()))))` | `True` | Orden de campos irrelevante |
| `idem.resumen(sol)==idem.resumen({**sol,'version':2})` | `False` | Intención distinta |
| `idem.Libro().consultar('A','ANA','K',sol,True)` | `('NUEVO', None)` | Clave nueva |
| `libro().consultar('A','ANA','K',sol,True)` | `('REPETIR', (200, 2))` | Repetición |
| `libro().consultar('A','ANA','K',{**sol,'version':2},True)` | `('CONFLICTO', None)` | Conflicto |
| `libro().consultar('B','DANI','K',sol,True)` | `('NUEVO', None)` | Separación por tenant |
| `libro().consultar('A','BETO','K',sol,True)` | `('NUEVO', None)` | Separación por actor |
| `libro().consultar('A','ANA','K',sol,False)` | `('DENEGADO', None)` | Revocación antes de devolver resultado |
| `rechazo(idem.resumen,{**sol,'version':True})` | `'ValueError'` | Intención inválida |
| `rechazo(idem.resumen,{**sol,'extra':1})` | `'ValueError'` | Esquema cerrado |
| `cache().obtener(s['ANA'],aprobado,2,'p1')` | `'Informe A'` | Hit autorizado |
| `cache().obtener(s['DANI'],aprobado,2,'p1')` | `None` | Otro tenant |
| `cache().obtener(s['CLARA'],aprobado,2,'p1')` | `None` | Otro usuario sin entrada |
| `cache().obtener(replace(s['ANA'],activo=False),aprobado,2,'p1')` | `None` | Revocación |
| `cache().obtener(s['ANA'],aprobado,3,'p1')` | `None` | Versión nueva |
| `cache().obtener(s['ANA'],aprobado,2,'p2')` | `None` | Política nueva |
| `cache().invalidar('A','D-1')` | `1` | Purga del ámbito correcto |
| `cache().invalidar('B','D-1')` | `0` | No purgar otra pertenencia |

## Presupuestos y observabilidad

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `cuota([('A',0,3)])` | `[(True, 0)]` | Consumo en frontera |
| `cuota([('A',0,3),('A',1,1)])` | `[(True, 0), (False, 0)]` | Saldo agotado |
| `cuota([('A',0,2),('A',1,2)])` | `[(True, 1), (False, 1)]` | Costo supera saldo |
| `cuota([('A',0,3),('B',1,3)])` | `[(True, 0), (True, 0)]` | Presupuesto separado |
| `cuota([('A',0,3),('A',9,1),('A',10,3)])` | `[(True, 0), (False, 0), (True, 0)]` | Cambio de periodo |
| `rechazo(cu.Presupuesto,0,10)` | `'ValueError'` | Límite inválido |
| `rechazo(cuota,[('A',1,1),('A',0,1)])` | `'ValueError'` | Reloj retrocede |
| `rechazo(cuota,[('A',0,0)])` | `'ValueError'` | Costo cero |
| `au.serializar(e)` | `'{"accion":"leer","actor":"ANA","correlacion":"C-1","resultado":"denegado","tenant":"A","version":0}'` | Evento estructurado |
| `set(json.loads(au.serializar(e)))==au.CAMPOS` | `True` | Esquema exacto |
| `rechazo(au.serializar,{**e,'titulo':'Informe A'})` | `'ValueError'` | Dato extra excluido |
| `rechazo(au.serializar,{**e,'resultado':'otro'})` | `'ValueError'` | Categoría inválida |
| `rechazo(au.serializar,{**e,'version':True})` | `'ValueError'` | Tipo versión |
| `json.loads(au.serializar(e))['version']` | `0` | Sin versión divulgada en denegación |
| `rs.ejemplo()['integridad']` | `True` | Comprobación física y FK |
| `rs.ejemplo()['copia_conserva']` | `True` | Estado anterior preservado |
| `rs.ejemplo()['difiere_origen']` | `True` | Independencia |
| `rs.ejemplo()['aislamiento']` | `True` | Condición de acceso del fixture |

## Integridad, retest y decisión

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `ev.digest(f)` | `'ce75f3690bea65c65a735d28f850080fb4775d8a437a035385a13518fb93910c'` | Hash del objeto de aula |
| `ev.digest(f)==ev.digest(dict(reversed(list(f.items()))))` | `True` | Orden de claves |
| `ev.verificar([f],m)` | `True` | Manifiesto coincide |
| `ev.verificar([] ,m)` | `False` | Fila perdida |
| `ev.verificar([{**f,'resultado':'FALLA'}],m)` | `False` | Observación cambiada |
| `rechazo(ev.manifiesto,[f,f])` | `'ValueError'` | Caso duplicado |
| `rechazo(ev.manifiesto,[{**f,'extra':1}])` | `'ValueError'` | Campos extra |
| `rt.resolver(ant,des,'v1','v2',['PASA'])` | `'DEMOSTRACION'` | Baseline simulado: demostración |
| `rt.resolver(ant,des,'v1','v2',['FALLA'])` | `'REGRESION'` | Regresión |
| `rt.resolver(ant,des,'v1','v2',['BLOQUEADO'])` | `'PENDIENTE'` | Caso bloqueado |
| `rt.resolver(ant,des,'v1','v2',[])` | `'PENDIENTE'` | Sin regresiones |
| `rt.resolver(ant,{**des,'fixture':'F2'},'v1','v2',['PASA'])` | `'NO_COMPARABLE'` | Cambio de fixture |
| `rt.resolver(ant,{**des,'resultado':'FALLA'},'v1','v2',['PASA'])` | `'PERSISTE'` | Persiste |
| `rt.resolver({**ant,'resultado':'PASA'},des,'v1','v2',['PASA'])` | `'SIN_FALLA_BASELINE'` | Sin falla basal |
| `rt.resolver(None,des,'v1','v2',['PASA'])` | `'PENDIENTE'` | Falta baseline |
| `ca.puerta(controles,'a','a')` | `'CANDIDATO_A_APROBACION'` | Candidato simbólico |
| `ca.puerta(controles,'a','b')` | `'ARTEFACTO_DISTINTO'` | Artefacto incompatible |
| `ca.puerta({**controles,'restore':'FALLA'},'a','a')` | `'DETENER'` | Detener |
| `ca.puerta({**controles,'monitoreo':'NO_EJECUTADO'},'a','a')` | `'PENDIENTE'` | Pendiente |
| `ca.puerta({},'a','a')` | `'INCOMPLETO'` | Controles incompletos |
| `ca.puerta(controles,'a','a',True)` | `'REVISION_HUMANA'` | Excepción a revisión |
| `it.ejecutar()['resumen']['pasa']` | `12` | Casos integrados que pasan |
| `it.ejecutar()['resumen']['cobertura']` | `1.0` | Cobertura sobre 12 |
| `it.ejecutar()==it.ejecutar()` | `True` | Reproducibilidad del fixture |
| `[(f['caso'],f['resultado']) for f in it.ejecutar()['casos'][:3]]` | `[('C-01', 'PASA'), ('C-02', 'PASA'), ('C-03', 'PASA')]` | Resultados C-01 a C-03 |
| `ex.construir()['decision']` | `'PENDIENTE'` | Expediente no autoriza liberación |
| `[x['estado'] for x in ex.construir()['comparaciones']]` | `['DEMOSTRACION', 'DEMOSTRACION', 'DEMOSTRACION']` | Tres demostraciones |
| `ex.construir()['controles']['revision']` | `'BLOQUEADO'` | Revisión humana bloqueada |

**Total: 64 expresiones verificadas.**
