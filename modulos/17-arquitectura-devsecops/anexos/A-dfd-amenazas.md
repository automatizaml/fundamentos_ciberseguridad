# Anexo A — Arquitectura, clasificación, amenazas y trazabilidad

[Índice](../README.md) · [Preparación](preparacion.py)

Desde raíz del módulo, iniciar `python3 -B -i anexos/preparacion.py` e introducir las expresiones individualmente. Python 3.12.16, sin instalación, archivos de terceros o red; todos los objetos son de aula. La función rechazo muestra ValueError cuando se detecta una entrada fuera de contrato. La preparación construye un ZIP en memoria, nunca extrae/ejecuta archivos. No se consulta infraestructura.

## Inventario de componentes

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `(ns['browser'].zona,ns['browser'].tipo)` | `('externa', 'actor')` | Zona y tipo de browser |
| `(ns['edge'].zona,ns['edge'].tipo)` | `('borde', 'proceso')` | Zona y tipo de edge |
| `(ns['web'].zona,ns['web'].tipo)` | `('app', 'proceso')` | Zona y tipo de web |
| `(ns['api'].zona,ns['api'].tipo)` | `('app', 'proceso')` | Zona y tipo de api |
| `(ns['db'].zona,ns['db'].tipo)` | `('datos', 'almacen')` | Zona y tipo de db |
| `(ns['cola'].zona,ns['cola'].tipo)` | `('datos', 'almacen')` | Zona y tipo de cola |
| `(ns['worker'].zona,ns['worker'].tipo)` | `('app', 'proceso')` | Zona y tipo de worker |
| `(ns['repo'].zona,ns['repo'].tipo)` | `('desarrollo', 'almacen')` | Zona y tipo de repo |
| `(ns['ci'].zona,ns['ci'].tipo)` | `('build', 'proceso')` | Zona y tipo de ci |
| `(ns['registry'].zona,ns['registry'].tipo)` | `('artefactos', 'almacen')` | Zona y tipo de registry |
| `(ns['release'].zona,ns['release'].tipo)` | `('operacion', 'proceso')` | Zona y tipo de release |

## Inventario de flujos

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `(fs['F01'].origen,fs['F01'].destino,fs['F01'].dato,fs['F01'].canal)` | `('browser', 'edge', 'solicitud', 'https')` | Flujo principal F01 |
| `(fs['F02'].origen,fs['F02'].destino,fs['F02'].dato,fs['F02'].canal)` | `('edge', 'web', 'solicitud', 'https')` | Flujo principal F02 |
| `(fs['F03'].origen,fs['F03'].destino,fs['F03'].dato,fs['F03'].canal)` | `('web', 'api', 'contexto', 'https')` | Flujo principal F03 |
| `(fs['F04'].origen,fs['F04'].destino,fs['F04'].dato,fs['F04'].canal)` | `('api', 'db', 'documento', 'sql-tls')` | Flujo principal F04 |
| `(fs['F05'].origen,fs['F05'].destino,fs['F05'].dato,fs['F05'].canal)` | `('api', 'cola', 'tarea', 'tls')` | Flujo principal F05 |
| `(fs['F06'].origen,fs['F06'].destino,fs['F06'].dato,fs['F06'].canal)` | `('cola', 'worker', 'tarea', 'tls')` | Flujo principal F06 |
| `(fs['F07'].origen,fs['F07'].destino,fs['F07'].dato,fs['F07'].canal)` | `('worker', 'db', 'documento', 'sql-tls')` | Flujo principal F07 |
| `(fs['F08'].origen,fs['F08'].destino,fs['F08'].dato,fs['F08'].canal)` | `('repo', 'ci', 'fuente', 'https')` | Flujo principal F08 |
| `(fs['F09'].origen,fs['F09'].destino,fs['F09'].dato,fs['F09'].canal)` | `('ci', 'registry', 'artefacto', 'https')` | Flujo principal F09 |
| `(fs['F10'].origen,fs['F10'].destino,fs['F10'].dato,fs['F10'].canal)` | `('registry', 'release', 'artefacto', 'https')` | Flujo principal F10 |
| `len(d.NODOS)` | `11` | Total componentes |
| `len(d.FLUJOS)` | `10` | Total flujos |
| `d.validar(d.NODOS,d.FLUJOS)` | `[]` | Estructura consistente |
| `d.cruces(d.NODOS,d.FLUJOS)` | `('F01', 'F02', 'F04', 'F05', 'F06', 'F07', 'F08', 'F09', 'F10')` | Cruces identificados |
| `'F03' in d.cruces(d.NODOS,d.FLUJOS)` | `False` | Misma zona; sigue siendo otro proceso |
| `d.validar(d.NODOS+(d.NODOS[0],),d.FLUJOS)` | `['nodo duplicado']` | Identidad duplicada |
| `d.validar(d.NODOS,d.FLUJOS+(d.FLUJOS[0],))` | `['flujo duplicado']` | Flujo duplicado |
| `d.validar(d.NODOS,(replace(fs['F01'],destino='otro'),))` | `['flujo:F01']` | Referencia ausente |
| `d.validar(d.NODOS,(replace(fs['F01'],destino='browser'),))` | `['flujo:F01']` | Flujo a sí mismo |

## Clasificación y minimización

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `da.seleccionar(da.CAMPOS,'vista','confidencial','A','A')` | `('id', 'estado', 'titulo')` | Vista acotada |
| `da.seleccionar(da.CAMPOS,'vista','interno','A','A')` | `('id', 'estado')` | Techo inferior |
| `da.seleccionar(da.CAMPOS,'vista','publico','A','A')` | `()` | Nivel público sin datos de aula |
| `da.seleccionar(da.CAMPOS,'vista','restringido','A','A')` | `('id', 'estado', 'titulo')` | Techo alto no cambia finalidad |
| `da.seleccionar(da.CAMPOS,'lectura','restringido','A','A')` | `('cuerpo',)` | Lectura restringida |
| `da.seleccionar(da.CAMPOS,'lectura','confidencial','A','A')` | `()` | Nivel insuficiente |
| `da.seleccionar(da.CAMPOS,'auditoria','interno','A','A')` | `('id', 'estado')` | Auditoría mínima |
| `da.seleccionar(da.CAMPOS,'operacion','restringido','A','A')` | `('referencia_clave',)` | Referencia ficticia |
| `da.seleccionar(da.CAMPOS,'vista','restringido','A','B')` | `()` | Otro ámbito |
| `da.seleccionar(da.CAMPOS,'vista','restringido','','')` | `()` | Ámbito vacío |
| `da.seleccionar(da.CAMPOS,'otro','restringido','A','A')` | `()` | Finalidad ajena |
| `da.autorizar(replace(da.CAMPOS[0],clase='otra'),'vista','restringido','A','A')` | `False` | Clasificación desconocida |

## Hipótesis STRIDE

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `(amen['T01'].objetivo,amen['T01'].categoria,amen['T01'].requisito)` | `('F01', 'S', 'R01')` | Hipótesis T01, objetivo/categoría/requisito |
| `(amen['T02'].objetivo,amen['T02'].categoria,amen['T02'].requisito)` | `('F03', 'T', 'R02')` | Hipótesis T02, objetivo/categoría/requisito |
| `(amen['T03'].objetivo,amen['T03'].categoria,amen['T03'].requisito)` | `('api', 'R', 'R03')` | Hipótesis T03, objetivo/categoría/requisito |
| `(amen['T04'].objetivo,amen['T04'].categoria,amen['T04'].requisito)` | `('F04', 'I', 'R04')` | Hipótesis T04, objetivo/categoría/requisito |
| `(amen['T05'].objetivo,amen['T05'].categoria,amen['T05'].requisito)` | `('F05', 'D', 'R05')` | Hipótesis T05, objetivo/categoría/requisito |
| `(amen['T06'].objetivo,amen['T06'].categoria,amen['T06'].requisito)` | `('worker', 'E', 'R06')` | Hipótesis T06, objetivo/categoría/requisito |
| `(amen['T07'].objetivo,amen['T07'].categoria,amen['T07'].requisito)` | `('F09', 'T', 'R07')` | Hipótesis T07, objetivo/categoría/requisito |
| `(amen['T08'].objetivo,amen['T08'].categoria,amen['T08'].requisito)` | `('ci', 'E', 'R08')` | Hipótesis T08, objetivo/categoría/requisito |
| `(amen['T09'].objetivo,amen['T09'].categoria,amen['T09'].requisito)` | `('web', 'I', 'R09')` | Hipótesis T09, objetivo/categoría/requisito |
| `(amen['T10'].objetivo,amen['T10'].categoria,amen['T10'].requisito)` | `('F10', 'R', 'R10')` | Hipótesis T10, objetivo/categoría/requisito |
| `st.revisar(st.AMENAZAS)` | `[]` | Registro consistente |
| `st.resumen(st.AMENAZAS)` | `{'S': 1, 'T': 2, 'R': 2, 'I': 2, 'D': 1, 'E': 2}` | Distribución, no riesgo |
| `st.revisar([replace(amen['T01'],objetivo='otro')])` | `['T01']` | Objetivo ajeno |
| `st.revisar([replace(amen['T01'],categoria='X')])` | `['T01']` | Categoría inválida |
| `st.revisar([amen['T01'],amen['T01']])` | `['T01']` | ID repetido |
| `st.revisar([replace(amen['T01'],requisito='')])` | `['T01']` | Requisito ausente |

## Matriz ordinal

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `ri.nivel(ri.Valor(1,1))` | `'BAJO'` | Impacto 1, plausibilidad 1, hipótesis |
| `ri.nivel(ri.Valor(1,2))` | `'BAJO'` | Impacto 1, plausibilidad 2, hipótesis |
| `ri.nivel(ri.Valor(1,3))` | `'MEDIO'` | Impacto 1, plausibilidad 3, hipótesis |
| `ri.nivel(ri.Valor(2,1))` | `'BAJO'` | Impacto 2, plausibilidad 1, hipótesis |
| `ri.nivel(ri.Valor(2,2))` | `'MEDIO'` | Impacto 2, plausibilidad 2, hipótesis |
| `ri.nivel(ri.Valor(2,3))` | `'ALTO'` | Impacto 2, plausibilidad 3, hipótesis |
| `ri.nivel(ri.Valor(3,1))` | `'MEDIO'` | Impacto 3, plausibilidad 1, hipótesis |
| `ri.nivel(ri.Valor(3,2))` | `'ALTO'` | Impacto 3, plausibilidad 2, hipótesis |
| `ri.nivel(ri.Valor(3,3))` | `'CRITICO'` | Impacto 3, plausibilidad 3, hipótesis |
| `ri.nivel(ri.Valor(None,2))` | `'INCIERTO'` | Sin evaluación de impacto |
| `ri.nivel(ri.Valor(2,None))` | `'INCIERTO'` | Sin evaluación de plausibilidad |
| `rechazo(ri.nivel,ri.Valor(True,1))` | `'ValueError'` | Bool fuera de escala |
| `rechazo(ri.nivel,ri.Valor(3,4))` | `'ValueError'` | Fuera de escala |
| `ri.residual(ri.Valor(3,3),ri.Valor(3,1),'PASA')` | `{'inicial': 'CRITICO', 'residual': 'MEDIO'}` | Residual hipotético acreditado en modelo |
| `ri.residual(ri.Valor(3,3),ri.Valor(3,1),'FALLA')` | `{'inicial': 'CRITICO', 'residual': 'NO_VERIFICADO'}` | Sin crédito por control fallido |
| `ri.residual(ri.Valor(3,3),ri.Valor(3,1),'BLOQUEADO')` | `{'inicial': 'CRITICO', 'residual': 'NO_VERIFICADO'}` | Sin crédito por bloqueo |

## Trazabilidad

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `tr.ejemplo()` | `{'requisitos': 10, 'con_prueba': 10, 'pasa': 1}` | Un pase de diez, aunque todos mapeados |
| `tr.medir(st.AMENAZAS,tr.MAPA,{})['con_prueba']` | `10` | Plan completo |
| `tr.medir(st.AMENAZAS,tr.MAPA,{})['pasa']` | `0` | Sin pase observado |
| `tr.medir(st.AMENAZAS,{}, {})['filas'][0]` | `('R01', None, 'SIN_PRUEBA')` | Caso sin prueba |
| `tr.medir(st.AMENAZAS,tr.MAPA,{})['filas'][0]` | `('R01', 'P01', 'NO_EJECUTADO')` | Caso no ejecutado |
| `tr.medir(st.AMENAZAS,tr.MAPA,{'P01':'BLOQUEADO'})['filas'][0]` | `('R01', 'P01', 'BLOQUEADO')` | Caso bloqueado |
| `tr.medir(st.AMENAZAS,tr.MAPA,{'P01':'FALLA'})['filas'][0]` | `('R01', 'P01', 'FALLA')` | Falla observada |
| `tr.medir(st.AMENAZAS,tr.MAPA,{'P01':'PASA'})['filas'][0]` | `('R01', 'P01', 'PASA')` | Pase observado |
| `rechazo(tr.medir,st.AMENAZAS,{'OTRO':'P01'},{})` | `'ValueError'` | Requisito ajeno al plan |
| `rechazo(tr.medir,st.AMENAZAS,tr.MAPA,{'P99':'PASA'})` | `'ValueError'` | Observación ajena |
| `rechazo(tr.medir,st.AMENAZAS,tr.MAPA,{'P01':'OK'})` | `'ValueError'` | Estado no válido |

**85 expresiones verificadas.** No representan 85 controles independientes.
