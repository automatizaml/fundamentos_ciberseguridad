# Anexo C — Evidencia, configuración, prioridad y retest

Desde la carpeta del módulo, abre una sesión interactiva en una VM propia aislada: `PYTHONPATH=codigo python3 -Bi anexos/preparacion.py`. Copia cada expresión en el prompt Python o consulta [preparación](preparacion.py). Todos son observaciones/cálculos de fixtures, no acciones sobre activos. Se ejecutaron con Python 3.12.16; resultados reales de aula. Valores de salida se representan mediante repr; None es N/D.

## Evidencia y examen

| Expresión | Propósito e interpretación | Resultado |
|---|---|---|
| `len(b)` | Longitud de bytes de evidencia | `55` |
| `len(ev.sha(b))` | Longitud de digest hex | `64` |
| `ev.sha(b)==hashlib.sha256(b).hexdigest()` | Contraste con biblioteca | `True` |
| `json.loads(b)["caso"]` | ID de caso | `'T1'` |
| `json.loads(b)["estado"]` | Resultado mínimo | `'pasa'` |
| `ev.sintetizar({"estado":"pasa","codigo":403,"build":"B1","caso":"T1"})==b` | Orden de campos | `True` |
| `m[0].id` | Identidad | `'E1'` |
| `m[0].tamaño` | Tamaño registrado | `55` |
| `m[0].digest==ev.sha(b)` | Digest del objeto | `True` |
| `ev.verificar({"E1":b},m)` | Consistencia exacta | `True` |
| `ev.verificar({"E1":b+b"!"},m)` | Cambio de bytes | `False` |
| `ev.verificar({},m)` | Faltante | `False` |
| `ev.verificar({"E1":b,"E2":b"x"},m)` | Adicional | `False` |
| `ev.verificar({"E9":b},m)` | ID cambiado | `False` |
| `ev.verificar({"../E1":b},m)` | ID fuera de perfil | `False` |
| `ev.manifiesto({"E2":b"x","E1":b})==ev.manifiesto({"E1":b,"E2":b"x"})` | Orden determinista | `True` |
| `ev.sha(b)!=ev.sha(b+b"\n")` | Cambio salto de línea | `True` |
| `conf.revisar(reglas,{"debug":False,"registro":True})["T1"].value` | Control correcto | `'pasa'` |
| `conf.revisar(reglas,{"debug":True,"registro":True})["T1"].value` | Desviación | `'falla'` |
| `conf.revisar(reglas,{"debug":0})["T1"].value` | Booleano no equivalente a int | `'falla'` |
| `conf.revisar(reglas,{"debug":"false"})["T1"].value` | Cadena no equivale | `'falla'` |
| `conf.revisar(reglas,{})["T2"].value` | Ausencia | `'indeterminado'` |
| `conf.revisar(reglas,{"registro":None})["T2"].value` | Desconocido | `'indeterminado'` |
| `conf.revisar(reglas,{"registro":True})["T2"].value` | Registro conforme | `'pasa'` |

## Priorización contextual

| Expresión | Propósito e interpretación | Resultado |
|---|---|---|
| `pr.priorizar(ctx,hoy)[0]` | Base P2 | `'P2'` |
| `pr.priorizar(replace(ctx,impacto=3),hoy)[0]` | Impacto mayor | `'P1'` |
| `pr.priorizar(replace(ctx,exposicion="externa"),hoy)[0]` | Exposición externa | `'P1'` |
| `pr.priorizar(replace(ctx,exposicion="desconocida"),hoy)[0]` | Incertidumbre exposición | `'P1'` |
| `pr.priorizar(replace(ctx,control_verificado=False),hoy)[0]` | Mitigación no verificada | `'P1'` |
| `pr.priorizar(replace(ctx,esencial=True,impacto=4,exposicion="externa"),hoy)[0]` | P0 por contexto | `'P0'` |
| `pr.priorizar(replace(ctx,kev=True),hoy)[0]` | KEV sintético relevante | `'P0'` |
| `pr.priorizar(replace(ctx,kev=True,exposicion="aislada"),hoy)[0]` | Señal, aislado no P0 automático | `'P1'` |
| `pr.priorizar(replace(ctx,epss=.1,fecha_epss=hoy),hoy)[0]` | Umbral de aula | `'P1'` |
| `pr.priorizar(replace(ctx,epss=.099,fecha_epss=hoy),hoy)[0]` | Debajo umbral | `'P2'` |
| `pr.priorizar(replace(ctx,epss=.9,fecha_epss=hoy-timedelta(days=7)),hoy)[0]` | Día 7 vigente | `'P1'` |
| `pr.priorizar(replace(ctx,epss=.9,fecha_epss=hoy-timedelta(days=8)),hoy)[0]` | Día 8 no vigente | `'P2'` |
| `pr.priorizar(replace(ctx,epss=.9,fecha_epss=hoy-timedelta(days=8)),hoy)[1]` | Razón de incertidumbre | `['EPSS_no_disponible_o_vencido', 'seguimiento']` |
| `pr.priorizar(replace(ctx,cvss=9.8),hoy)[0]` | No determina solo prioridad | `'P2'` |
| `pr.priorizar(replace(ctx,confirmado=False),hoy)[0]` | Candidato | `'VALIDAR'` |
| `pr.priorizar(replace(ctx,confirmado=False,kev=True),hoy)[0]` | Validación urgente | `'VALIDAR_URGENTE'` |
| `pr.priorizar(replace(ctx,confirmado=False,esencial=True,impacto=4,exposicion="externa"),hoy)[0]` | Candidato de impacto potencial | `'VALIDAR_URGENTE'` |

## Historial, exportación y caso final

| Expresión | Propósito e interpretación | Resultado |
|---|---|---|
| `h.fase.value` | Corrección declarada no es cierre | `'corregido_declarado'` |
| `len(h.eventos)` | Historial previo | `2` |
| `h.build` | Nueva versión | `'B2'` |
| `rt().fase.value` | Cierre de aula | `'cerrado'` |
| `rt(base_pasa=False).fase.value` | Regresión | `'reabierto'` |
| `rt(denegacion_pasa=False).fase.value` | Defecto sigue | `'reabierto'` |
| `rt(base_pasa=None).fase.value` | Inconcluso no cierra | `'corregido_declarado'` |
| `rt(mismo_control=False).fase.value` | Control diferente | `'corregido_declarado'` |
| `len(rt().eventos)` | Evento de retest agregado | `3` |
| `len(h.eventos)` | Objeto anterior intacto | `2` |
| `json.loads(re.exportar([f])[0])[0]["id"]` | ID en JSON | `'H1'` |
| `list(csv.DictReader(io.StringIO(re.exportar([f])[1])))[0]["build"]` | Build en CSV | `'B1'` |
| `json.loads(re.exportar([f])[0])==list(csv.DictReader(io.StringIO(re.exportar([f])[1])))` | Correspondencia de representaciones | `True` |
| `re.exportar([f,replace(f,id="H2")])==re.exportar([replace(f,id="H2"),f])` | Orden de entrada no altera salida | `True` |
| `inte.ejecutar()["antes"]["tasa_pasa"]` | Antes, desviación | `0.5` |
| `inte.ejecutar()["despues"]["tasa_pasa"]` | Después, dos casos pasan | `1.0` |
| `inte.ejecutar()["antes"]["cobertura"]` | Cobertura B1 | `1.0` |
| `inte.ejecutar()["despues"]["cobertura"]` | Cobertura B2 | `1.0` |
| `inte.ejecutar()["objetos"]` | Evidencias de dos builds | `4` |
| `inte.ejecutar()["cierre"]` | Estado limitado de hallazgo | `'cerrado'` |
| `inte.ejecutar()==inte.ejecutar()` | Repetibilidad | `True` |

No interpretar valores de fixtures como evidencia jurídica, evaluación de un producto real, severidad CVSS calculada o permiso para ejecutar acciones externas.
