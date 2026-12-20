# A — Inventario, evidencia y calidad

[Volver al módulo](../README.md)

Desde la raíz del módulo, solo objetos sintéticos. Inicia `PYTHONPATH=codigo python3 -Bi anexos/preparacion.py` y pega una expresión por vez. Las salidas se obtuvieron con Python 3.12; son resultados de este modelo, no de infraestructura real. Los identificadores y dominios son ficticios.

## Identidad

| Expresión | Resultado verificado | Lectura |
|---|---|---|
| `len(a)` | `2` | Filas declaradas |
| `len(i.indexar(a))` | `2` | Claves únicas |
| `a[0].clave.recurso == a[1].clave.recurso` | `True` | ID local repetido |
| `a[0].clave == a[1].clave` | `False` | Identidad completa distinta |
| `a[0].clave.cuenta` | `'A'` | Cuenta de origen |
| `a[0].ip == a[1].ip` | `True` | IP no identifica por sí sola |
| `len(i.colisiones(a))` | `1` | Colisiones por ambiente |
| `len(i.colisiones([a[0],replace(a[1],ambiente='pre')]))` | `0` | Otro ambiente |
| `len(i.colisiones([a[0],replace(a[1],ciclo='retirado')]))` | `0` | Recurso retirado |
| `replace(a[0],ip='192.0.2.20').clave==a[0].clave` | `True` | Dirección mutable |
| `replace(a[0],nombre='api-nueva').clave==a[0].clave` | `True` | Nombre mutable |
| `sorted({x.dueño for x in a})` | `['equipo-a', 'equipo-b']` | Responsables diferenciados |

## Vigencia de evidencias

| Expresión | Resultado verificado | Lectura |
|---|---|---|
| `o.reconciliar(obs,'VM1','build',t+timedelta(minutes=0),timedelta(hours=1))[0].value` | `'conflicto'` | Corte 0 min desde observación; ventana inclusiva 60 min |
| `o.reconciliar(obs,'VM1','build',t+timedelta(minutes=15),timedelta(hours=1))[0].value` | `'conflicto'` | Corte 15 min desde observación; ventana inclusiva 60 min |
| `o.reconciliar(obs,'VM1','build',t+timedelta(minutes=30),timedelta(hours=1))[0].value` | `'conflicto'` | Corte 30 min desde observación; ventana inclusiva 60 min |
| `o.reconciliar(obs,'VM1','build',t+timedelta(minutes=45),timedelta(hours=1))[0].value` | `'conflicto'` | Corte 45 min desde observación; ventana inclusiva 60 min |
| `o.reconciliar(obs,'VM1','build',t+timedelta(minutes=59),timedelta(hours=1))[0].value` | `'conflicto'` | Corte 59 min desde observación; ventana inclusiva 60 min |
| `o.reconciliar(obs,'VM1','build',t+timedelta(minutes=60),timedelta(hours=1))[0].value` | `'conflicto'` | Corte 60 min desde observación; ventana inclusiva 60 min |
| `o.reconciliar(obs,'VM1','build',t+timedelta(minutes=61),timedelta(hours=1))[0].value` | `'vencido'` | Corte 61 min desde observación; ventana inclusiva 60 min |
| `o.reconciliar(obs,'VM1','build',t+timedelta(minutes=90),timedelta(hours=1))[0].value` | `'vencido'` | Corte 90 min desde observación; ventana inclusiva 60 min |
| `o.reconciliar(obs,'VM1','build',t+timedelta(minutes=120),timedelta(hours=1))[0].value` | `'vencido'` | Corte 120 min desde observación; ventana inclusiva 60 min |
| `o.reconciliar(obs[:1],'VM1','build',t,timedelta(hours=1))[1]` | `'B1'` | Fuente única disponible |
| `o.reconciliar(obs,'VM1','build',t,timedelta(hours=1))[2]` | `('E1', 'E2')` | Referencias en conflicto |
| `o.reconciliar([],'VM1','build',t,timedelta(hours=1))[0].value` | `'desconocido'` | Sin observación |
| `o.reconciliar(obs,'VM2','build',t,timedelta(hours=1))[0].value` | `'desconocido'` | Activo no observado |
| `o.reconciliar(obs,'VM1','version',t,timedelta(hours=1))[0].value` | `'desconocido'` | Campo no observado |
| `o.reconciliar([obs[0],replace(obs[1],valor='B1')],'VM1','build',t,timedelta(hours=1))[0].value` | `'conocido'` | Consenso de fuentes |
| `t.isoformat()` | `'2026-12-20T12:00:00+00:00'` | Corte UTC |
| `(t+timedelta(hours=1)-t).total_seconds()` | `3600.0` | Antigüedad segundos |

## Deriva

| Expresión | Resultado verificado | Lectura |
|---|---|---|
| `dr.comparar(snap1,snap2)['nuevos']` | `(('VM1', 'HOST', 'proxy'),)` | Hallazgos de altas en cobertura previa |
| `dr.comparar(snap1,snap2)['previo_desconocido']` | `()` | Sin cobertura anterior |
| `dr.comparar(snap1,snap2)['retirados_observados']` | `()` | Retiro observado |
| `dr.comparar(snap1,snap2)['actual_desconocido']` | `(('VM2', 'HOST', 'bd'),)` | Ausencia sin cobertura actual |
| `dr.comparar(snap1,snap2)['cambiados']` | `(('VM1', 'HOST', 'api'),)` | Perfil distinto |
| `dr.comparar(snap1,snap2)['iguales']` | `()` | Mismo perfil |
| `snap1.revision` | `'S1'` | Revisión anterior |
| `snap2.revision` | `'S2'` | Revisión posterior |
| `sorted(snap2.cobertura)` | `['VM1']` | Universo efectivamente cubierto |
| `dr.comparar(snap1,replace(snap2,cobertura=snap2.cobertura.union({'VM2'})))['retirados_observados']` | `(('VM2', 'HOST', 'bd'),)` | Diferencia bajo cobertura completa |
| `len(dr.indexar(snap1))` | `2` | Filas de snapshot previo |
| `len(dr.indexar(snap2))` | `2` | Filas de snapshot actual |

## Métricas

| Expresión | Resultado verificado | Lectura |
|---|---|---|
| `me.demo()['universo']` | `3` | Denominador |
| `me.demo()['vigente']` | `1` | Evidencia fresca |
| `me.demo()['vencida']` | `1` | Evidencia vencida |
| `me.demo()['desconocida']` | `1` | Sin evidencia suficiente |
| `me.demo()['sin_dueño']` | `1` | Responsabilidad pendiente |
| `me.demo()['cobertura_fresca']` | `0.3333333333333333` | Fracción cubierta |
| `me.resumen(['X'],[me.Ficha('X',t-timedelta(days=0),'equipo','E1')],t,timedelta(days=7))['vigente']` | `1` | Evidencia de 0 días |
| `me.resumen(['X'],[me.Ficha('X',t-timedelta(days=1),'equipo','E1')],t,timedelta(days=7))['vigente']` | `1` | Evidencia de 1 días |
| `me.resumen(['X'],[me.Ficha('X',t-timedelta(days=2),'equipo','E1')],t,timedelta(days=7))['vigente']` | `1` | Evidencia de 2 días |
| `me.resumen(['X'],[me.Ficha('X',t-timedelta(days=3),'equipo','E1')],t,timedelta(days=7))['vigente']` | `1` | Evidencia de 3 días |
| `me.resumen(['X'],[me.Ficha('X',t-timedelta(days=4),'equipo','E1')],t,timedelta(days=7))['vigente']` | `1` | Evidencia de 4 días |
| `me.resumen(['X'],[me.Ficha('X',t-timedelta(days=5),'equipo','E1')],t,timedelta(days=7))['vigente']` | `1` | Evidencia de 5 días |
| `me.resumen(['X'],[me.Ficha('X',t-timedelta(days=6),'equipo','E1')],t,timedelta(days=7))['vigente']` | `1` | Evidencia de 6 días |
| `me.resumen(['X'],[me.Ficha('X',t-timedelta(days=7),'equipo','E1')],t,timedelta(days=7))['vigente']` | `1` | Evidencia de 7 días |
| `me.resumen(['X'],[me.Ficha('X',t-timedelta(days=8),'equipo','E1')],t,timedelta(days=7))['vigente']` | `0` | Evidencia de 8 días |
| `me.resumen(['X'],[me.Ficha('X',t-timedelta(days=9),'equipo','E1')],t,timedelta(days=7))['vigente']` | `0` | Evidencia de 9 días |
| `me.estado_excepcion(me.Excepcion('E1','equipo',t+timedelta(days=-1),'E2'),t)` | `'vencida'` | Vencimiento relativo al corte: -1 días |
| `me.estado_excepcion(me.Excepcion('E1','equipo',t+timedelta(days=0),'E2'),t)` | `'vencida'` | Vencimiento relativo al corte: 0 días |
| `me.estado_excepcion(me.Excepcion('E1','equipo',t+timedelta(days=1),'E2'),t)` | `'vigente_documental'` | Vencimiento relativo al corte: 1 días |
| `me.estado_excepcion(me.Excepcion('E1','equipo',t+timedelta(days=7),'E2'),t)` | `'vigente_documental'` | Vencimiento relativo al corte: 7 días |
| `me.resumen([],[],t,timedelta(days=7))['cobertura_fresca']` | `None` | Denominador vacío |
| `me.resumen(['X'],[],t,timedelta(days=7))['desconocida']` | `1` | Activo esperado sin ficha |
| `round(me.demo()['cobertura_fresca']*100,2)` | `33.33` | Porcentaje informativo |

**64 expresiones evaluadas.**
