# C — Señales, estadística, priorización y cartera

[Volver al módulo](../README.md)

Ejecutar desde la raíz del módulo, `PYTHONPATH=codigo python3 -Bi anexos/preparacion.py`. Pegar cada expresión por separado; evaluadas con Python 3.12. Datos inventados. No consultar feeds, sistemas o datos reales. Los outputs son representaciones Python; el redondeo mostrado no altera el modelo.

## Umbrales

| Expresión | Resultado | Interpretación |
|---|---|---|
| `e.evaluar(rows,D('0'))['cobertura']` | `Decimal('1')` | Umbral 0: cobertura |
| `e.evaluar(rows,D('0'))['precision']` | `Decimal('0.375')` | Umbral 0: precision |
| `e.evaluar(rows,D('0'))['esfuerzo']` | `Decimal('1')` | Umbral 0: esfuerzo |
| `e.evaluar(rows,D('0'))['tp']` | `3` | Umbral 0: tp |
| `e.evaluar(rows,D('0'))['fn']` | `0` | Umbral 0: fn |
| `e.evaluar(rows,D('.05'))['cobertura']` | `Decimal('1')` | Umbral .05: cobertura |
| `e.evaluar(rows,D('.05'))['precision']` | `Decimal('0.5')` | Umbral .05: precision |
| `e.evaluar(rows,D('.05'))['esfuerzo']` | `Decimal('0.75')` | Umbral .05: esfuerzo |
| `e.evaluar(rows,D('.05'))['tp']` | `3` | Umbral .05: tp |
| `e.evaluar(rows,D('.05'))['fn']` | `0` | Umbral .05: fn |
| `e.evaluar(rows,D('.2'))['cobertura']` | `Decimal('0.6666666666666666666666666667')` | Umbral .2: cobertura |
| `e.evaluar(rows,D('.2'))['precision']` | `Decimal('0.5')` | Umbral .2: precision |
| `e.evaluar(rows,D('.2'))['esfuerzo']` | `Decimal('0.5')` | Umbral .2: esfuerzo |
| `e.evaluar(rows,D('.2'))['tp']` | `2` | Umbral .2: tp |
| `e.evaluar(rows,D('.2'))['fn']` | `1` | Umbral .2: fn |
| `e.evaluar(rows,D('.4'))['cobertura']` | `Decimal('0.6666666666666666666666666667')` | Umbral .4: cobertura |
| `e.evaluar(rows,D('.4'))['precision']` | `Decimal('0.6666666666666666666666666667')` | Umbral .4: precision |
| `e.evaluar(rows,D('.4'))['esfuerzo']` | `Decimal('0.375')` | Umbral .4: esfuerzo |
| `e.evaluar(rows,D('.4'))['tp']` | `2` | Umbral .4: tp |
| `e.evaluar(rows,D('.4'))['fn']` | `1` | Umbral .4: fn |
| `e.evaluar(rows,D('.8'))['cobertura']` | `Decimal('0.3333333333333333333333333333')` | Umbral .8: cobertura |
| `e.evaluar(rows,D('.8'))['precision']` | `Decimal('1')` | Umbral .8: precision |
| `e.evaluar(rows,D('.8'))['esfuerzo']` | `Decimal('0.125')` | Umbral .8: esfuerzo |
| `e.evaluar(rows,D('.8'))['tp']` | `1` | Umbral .8: tp |
| `e.evaluar(rows,D('.8'))['fn']` | `2` | Umbral .8: fn |
| `e.evaluar(rows,D('1'))['cobertura']` | `Decimal('0')` | Umbral 1: cobertura |
| `e.evaluar(rows,D('1'))['precision']` | `None` | Umbral 1: precision |
| `e.evaluar(rows,D('1'))['esfuerzo']` | `Decimal('0')` | Umbral 1: esfuerzo |
| `e.evaluar(rows,D('1'))['tp']` | `0` | Umbral 1: tp |
| `e.evaluar(rows,D('1'))['fn']` | `3` | Umbral 1: fn |
| `e.evaluar(rows,D('.4'))['brier']` | `Decimal('0.214125')` | Error cuadrático |
| `e.evaluar(rows,D('.4'))['esperados']` | `Decimal('2.18')` | Suma de probabilidades |
| `e.calibracion(rows,[D(0),D('.2'),D('.6'),D(1)])` | `[(Decimal('0'), Decimal('0.2'), 4, Decimal('0.045'), Decimal('0.25')), (Decimal('0.2'), Decimal('0.6'), 2, Decimal('0.30'), Decimal('0.5')), (Decimal('0.6'), Decimal('1'), 2, Decimal('0.70'), Decimal('0.5'))]` | Grupos con media y frecuencia |
| `e.evaluar([],D('.4'))['precision']` | `None` | Denominador vacío |

## Señales

| Expresión | Resultado | Interpretación |
|---|---|---|
| `s.evaluar('LAB-0001',eps,kev,s.T0+timedelta(days=0),timedelta(days=2))['epss']` | `Decimal('0.08')` | Antigüedad 0 días, epss |
| `s.evaluar('LAB-0001',eps,kev,s.T0+timedelta(days=0),timedelta(days=2))['percentil']` | `Decimal('0.94')` | Antigüedad 0 días, percentil |
| `s.evaluar('LAB-0001',eps,kev,s.T0+timedelta(days=0),timedelta(days=2))['kev']` | `True` | Antigüedad 0 días, kev |
| `s.evaluar('LAB-0001',eps,kev,s.T0+timedelta(days=1),timedelta(days=2))['epss']` | `Decimal('0.08')` | Antigüedad 1 días, epss |
| `s.evaluar('LAB-0001',eps,kev,s.T0+timedelta(days=1),timedelta(days=2))['percentil']` | `Decimal('0.94')` | Antigüedad 1 días, percentil |
| `s.evaluar('LAB-0001',eps,kev,s.T0+timedelta(days=1),timedelta(days=2))['kev']` | `True` | Antigüedad 1 días, kev |
| `s.evaluar('LAB-0001',eps,kev,s.T0+timedelta(days=2),timedelta(days=2))['epss']` | `Decimal('0.08')` | Antigüedad 2 días, epss |
| `s.evaluar('LAB-0001',eps,kev,s.T0+timedelta(days=2),timedelta(days=2))['percentil']` | `Decimal('0.94')` | Antigüedad 2 días, percentil |
| `s.evaluar('LAB-0001',eps,kev,s.T0+timedelta(days=2),timedelta(days=2))['kev']` | `True` | Antigüedad 2 días, kev |
| `s.evaluar('LAB-0001',eps,kev,s.T0+timedelta(days=3),timedelta(days=2))['epss']` | `None` | Antigüedad 3 días, epss |
| `s.evaluar('LAB-0001',eps,kev,s.T0+timedelta(days=3),timedelta(days=2))['percentil']` | `None` | Antigüedad 3 días, percentil |
| `s.evaluar('LAB-0001',eps,kev,s.T0+timedelta(days=3),timedelta(days=2))['kev']` | `None` | Antigüedad 3 días, kev |
| `s.evaluar('LAB-0002',eps,kev,s.T0,timedelta(days=2))['kev']` | `False` | Ausencia en snapshot completo |
| `s.evaluar('LAB-0002',eps,replace(kev,completo=False),s.T0,timedelta(days=2))['kev']` | `None` | Ausencia no concluyente |

## Política de aula

| Expresión | Resultado | Interpretación |
|---|---|---|
| `p.decidir(casos[0])` | `'P1'` | Decisión caso 1 |
| `p.decidir(casos[1])` | `'P1'` | Decisión caso 2 |
| `p.decidir(casos[2])` | `'VALIDAR'` | Decisión caso 3 |
| `p.decidir(casos[3])` | `'P3'` | Decisión caso 4 |
| `p.decidir(replace(casos[3],epss=None))` | `'P2'` | P3 cambia epss=None |
| `p.decidir(replace(casos[3],kev=None))` | `'P2'` | P3 cambia kev=None |
| `p.decidir(replace(casos[3],kev=True))` | `'P1'` | P3 cambia kev=True |
| `p.decidir(replace(casos[3],control_verificado=False))` | `'P2'` | P3 cambia control_verificado=False |
| `p.decidir(replace(casos[3],alcance='permitido'))` | `'P2'` | P3 cambia alcance='permitido' |
| `p.decidir(replace(casos[3],alcance='desconocido'))` | `'P2'` | P3 cambia alcance='desconocido' |
| `p.decidir(replace(casos[3],impacto='alto'))` | `'P2'` | P3 cambia impacto='alto' |
| `p.decidir(replace(casos[3],evidencia=''))` | `'VALIDAR'` | P3 cambia evidencia='' |
| `p.decidir(replace(casos[3],aplicabilidad='indeterminado'))` | `'VALIDAR'` | P3 cambia aplicabilidad='indeterminado' |
| `p.decidir(replace(casos[3],aplicabilidad='no_afectado'))` | `'REVISAR_CIERRE'` | P3 cambia aplicabilidad='no_afectado' |

## Retest y cartera

| Expresión | Resultado | Interpretación |
|---|---|---|
| `re.cerrar(cambio,retest,re.T0)` | `'cierre_propuesto'` | Propuesta cierre |
| `re.cerrar(replace(cambio,autorizado=False),retest,re.T0)` | `'cambio_no_verificado'` | Cambio no verificado |
| `re.cerrar(cambio,replace(retest,runtime_verificado=False),re.T0)` | `'pendiente'` | Runtime pendiente |
| `re.cerrar(cambio,replace(retest,alcance_igual=False),re.T0)` | `'retest_no_comparable'` | Retest no comparable |
| `re.cerrar(cambio,replace(retest,regresion=False),re.T0)` | `'pendiente'` | Falta regresión |
| `it.ejecutar()['decisiones']` | `{'P1': 2, 'VALIDAR': 1, 'P3': 1}` | Resumen cartera |
| `it.ejecutar()['sin_score']` | `1` | Campo desconocido |
| `it.ejecutar()['filas'][0]['severidad']` | `'media'` | Media |
| `it.ejecutar()['filas'][0]['decision']` | `'P1'` | P1 |
| `it.ejecutar()==it.ejecutar()` | `True` | Reproducibilidad |
| `m.demo()['universo']` | `4` | Indicador universo |
| `m.demo()['sin_ficha']` | `1` | Indicador sin_ficha |
| `m.demo()['abiertos']` | `2` | Indicador abiertos |
| `m.demo()['vencidos']` | `2` | Indicador vencidos |
| `m.demo()['cerrados']` | `1` | Indicador cerrados |
| `m.demo()['cerrados_en_plazo']` | `1` | Indicador cerrados_en_plazo |
| `m.demo()['excepcion_vigente']` | `1` | Indicador excepcion_vigente |
| `m.demo()['cumplimiento_cerrados']` | `1.0` | Indicador cumplimiento_cerrados |

**80 expresiones evaluadas.**
