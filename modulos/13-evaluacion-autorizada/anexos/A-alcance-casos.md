# Anexo A — Alcance, plan, oráculos y guardia

Desde la carpeta del módulo, abre una sesión interactiva en una VM propia aislada: `PYTHONPATH=codigo python3 -Bi anexos/preparacion.py`. Copia cada expresión en el prompt Python o consulta [preparación](preparacion.py). Todos son observaciones/cálculos de fixtures, no acciones sobre activos. Se ejecutaron con Python 3.12.16; resultados reales de aula. Valores de salida se representan mediante repr; None es N/D.

## Autorización simbólica

| Expresión | Propósito e interpretación | Resultado |
|---|---|---|
| `a.revision` | Revisión aprobada | `1` |
| `a.inicio.isoformat()` | Inicio UTC inclusivo | `'2026-12-20T12:00:00+00:00'` |
| `a.fin.isoformat()` | Fin exclusivo | `'2026-12-20T14:00:00+00:00'` |
| `(a.fin-a.inicio).total_seconds()/60` | Ventana en minutos | `120.0` |
| `a.decidir(s)` | Solicitud exacta | `(True, 'permitido')` |
| `a.decidir(replace(s,actor="otro"))` | Identidad no permitida | `(False, 'sin_permiso_exacto')` |
| `a.decidir(replace(s,activo="prod-ficticia"))` | Exclusión prevalece | `(False, 'exclusion')` |
| `a.decidir(replace(s,activo="portal"))` | Sin coincidencia parcial | `(False, 'sin_permiso_exacto')` |
| `a.decidir(replace(s,accion=al.Accion.ENTREVISTAR))` | Método excluido por ausencia | `(False, 'sin_permiso_exacto')` |
| `a.decidir(replace(s,instante=a.fin))` | Frontera final | `(False, 'fuera_ventana')` |
| `a.decidir(replace(s,instante=a.inicio-timedelta(seconds=1)))` | Antes del inicio | `(False, 'fuera_ventana')` |
| `a.decidir(replace(s,instante=a.fin-timedelta(microseconds=1)))` | Último instante representable | `(True, 'permitido')` |
| `a.decidir(replace(s,instante=s.instante.replace(tzinfo=None)))` | Hora sin zona | `(False, 'hora_sin_zona')` |
| `replace(a,suspendido=True).decidir(s)` | Parada de sesión | `(False, 'sin_vigencia')` |
| `replace(a,aprobado=False).decidir(s)` | Sin aprobación | `(False, 'sin_vigencia')` |
| `sorted(a.excluidos)` | Exclusiones del fixture | `['prod-ficticia']` |
| `ca.activar(a,p,propietario=True,seguridad=True).revision` | Crear revisión nueva | `2` |
| `ca.demo()` | Permiso anterior y nuevo | `(False, True, 2)` |
| `p.anterior==a.revision` | Propuesta refiere a base | `True` |
| `len(p.permisos)` | Cardinalidad, no alcance real | `3` |

## Mapa de control y matriz

| Expresión | Propósito e interpretación | Resultado |
|---|---|---|
| `am.ejemplo()["F1"]["cruza"]` | Detectar frontera documentada | `True` |
| `am.ejemplo()["F1"]["faltan"]` | Faltantes del perfil | `['integridad']` |
| `am.ejemplo()["F2"]["faltan"]` | Lista vacía no implica eficacia | `[]` |
| `am.revisar([am.Nodo("A","z")],[am.Flujo("F","A","A","interno",frozenset())])` | Flujo interno según modelo | `{'F': {'cruza': False, 'faltan': []}}` |
| `am.revisar([am.Nodo("A","z")],[am.Flujo("F","A","A","reservado",frozenset())])` | Sensibilidad incluso dentro de zona | `{'F': {'cruza': False, 'faltan': ['confidencialidad', 'integridad']}}` |
| `ma.resumir(casos,rs,"B1")["aplicables"]` | Denominador plan | `3` |
| `ma.resumir(casos,rs,"B1")["concluyentes"]` | Casos con evidencia concluyente | `2` |
| `ma.resumir(casos,rs,"B1")["estados"]` | Distribución completa | `{'pasa': 1, 'falla': 1, 'pendiente': 1}` |
| `ma.resumir(casos,rs,"B1")["cobertura"]` | Cobertura concluyente | `0.6666666666666666` |
| `ma.resumir(casos,rs,"B1")["ponderada"]` | Cobertura por peso | `0.6666666666666666` |
| `ma.resumir(casos,rs,"B1")["tasa_pasa"]` | Tasa condicional | `0.5` |
| `ma.resumir(casos,rs,"B2")["estados"]` | Observación obsoleta | `{'pendiente': 3}` |
| `ma.resumir(casos,rs,"B2")["tasa_pasa"]` | Sin concluyentes no hay tasa | `None` |
| `ma.resumir(casos,[],"B1")["cobertura"]` | Plan no ejecutado | `0.0` |
| `ma.resumir([],[],"B1")["cobertura"]` | Población vacía | `None` |
| `ma.resumir(casos+[ma.Caso("T4","C3","A2",1,False)],rs,"B1")["aplicables"]` | No aplica excluido | `3` |
| `ma.resumir(casos,rs+[ma.Resultado("T3",E.BLOQUEADO,"B1")],"B1")["estados"]` | Bloqueo visible | `{'pasa': 1, 'falla': 1, 'bloqueado': 1}` |
| `ma.resumir(casos,rs+[ma.Resultado("T3",E.INDETERMINADO,"B1")],"B1")["concluyentes"]` | Indeterminado no concluye | `2` |
| `ma.resumir(casos,rs+[ma.Resultado("T3",E.PASA,"B1","E3")],"B1")["cobertura"]` | Cubrir caso restante | `1.0` |
| `ma.resumir(casos,rs+[ma.Resultado("T3",E.PASA,"B1","E3")],"B1")["tasa_pasa"]` | Nueva tasa con tres casos | `0.6666666666666666` |

## Oráculo y preflight

| Expresión | Propósito e interpretación | Resultado |
|---|---|---|
| `ora.evaluar(o,False,0).value` | Caso negativo conforme | `'pasa'` |
| `ora.evaluar(replace(o,contador_despues=3),False,0).value` | Efecto lateral | `'falla'` |
| `ora.evaluar(replace(o,estado_http=200),False,0).value` | Contrato negativo no cumplido | `'falla'` |
| `ora.evaluar(replace(o,estado_http=404),False,0).value` | 404 no es contrato de fixture | `'falla'` |
| `ora.evaluar(replace(o,estado_http=503),False,0).value` | Error de servicio | `'indeterminado'` |
| `ora.evaluar(replace(o,transporte_ok=False),False,0).value` | Fallo de transporte | `'indeterminado'` |
| `ora.evaluar(replace(o,identidad_fixture_ok=False),False,0).value` | Fixture incorrecto | `'indeterminado'` |
| `ora.evaluar(replace(o,evidencia=False),False,0).value` | Evidencia insuficiente | `'indeterminado'` |
| `ora.evaluar(replace(o,contador_despues=None),False,0).value` | Efecto desconocido | `'indeterminado'` |
| `ora.evaluar(replace(o,estado_http=201,contador_despues=3),True,1).value` | Mutación legítima | `'pasa'` |
| `ora.evaluar(replace(o,estado_http=201),True,1).value` | Operación aparentemente exitosa sin efecto | `'falla'` |
| `sim_pres([1,2],[10,10])` | Dos reservas y liberaciones | `[(True, 'reservada'), (True, 'reservada')]` |
| `sim_pres([1,2,3],[10,10,10])` | Cuota agotada | `[(True, 'reservada'), (True, 'reservada'), (False, 'cuota')]` |
| `sim_pres([1,2,3],[10,101,10])` | Latencia enclava parada | `[(True, 'reservada'), (False, 'latencia'), (False, 'latencia')]` |
| `sim_pres([1,10],[10,10])` | Ventana agotada | `[(True, 'reservada'), (False, 'ventana')]` |
| `sim_pres([2,1],[10,10])` | Reloj retrocede | `[(True, 'reservada'), (False, 'reloj')]` |
| `sim_pres([0],[100])` | Límite inclusive de latencia | `[(True, 'reservada')]` |
| `sim_pres([1],[float("nan")])` | Dato no finito | `[(False, 'latencia')]` |

No interpretar valores de fixtures como evidencia jurídica, evaluación de un producto real, severidad CVSS calculada o permiso para ejecutar acciones externas.
