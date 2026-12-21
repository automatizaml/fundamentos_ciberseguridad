# Anexo C — Configuración, análisis, artefactos y decisión

[Índice](../README.md) · [Preparación](preparacion.py)

Desde raíz del módulo, iniciar `python3 -B -i anexos/preparacion.py` e introducir las expresiones individualmente. Python 3.12.16, sin instalación, archivos de terceros o red; todos los objetos son de aula. La función rechazo muestra ValueError cuando se detecta una entrada fuera de contrato. La preparación construye un ZIP en memoria, nunca extrae/ejecuta archivos. No se consulta infraestructura.

## Baseline declarativo

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `cfg.revisar(cfg.BASE)` | `[]` | Modelo base |
| `cfg.revisar({**cfg.BASE,'imagen':'lab-app:latest'})` | `['imagen']` | Tag mutable fuera de contrato |
| `cfg.revisar({**cfg.BASE,'uid':0})` | `['uid']` | UID root |
| `cfg.revisar({**cfg.BASE,'uid':True})` | `['uid']` | Bool no es UID |
| `cfg.revisar({**cfg.BASE,'rootfs_lectura':False})` | `['rootfs']` | Raíz escribible |
| `cfg.revisar({**cfg.BASE,'privilegiado':True})` | `['privilegios']` | Modo privilegiado |
| `cfg.revisar({**cfg.BASE,'cap_drop':[]})` | `['capabilities']` | Capabilities no reducidas |
| `cfg.revisar({**cfg.BASE,'publicaciones':[8080]})` | `['publicacion']` | Publicación no prevista |
| `cfg.revisar({**cfg.BASE,'redes':['datos']})` | `['redes']` | Red no prevista |
| `cfg.revisar({**cfg.BASE,'secretos_ref':[]})` | `['referencias']` | Referencia ausente |
| `cfg.revisar({**cfg.BASE,'healthcheck':False})` | `['salud']` | Salud no declarada |
| `cfg.revisar({**cfg.BASE,'extra':1})` | `['esquema']` | Esquema cerrado |
| `cfg.revisar({**cfg.BASE,'uid':0,'publicaciones':[8080]})` | `['uid', 'publicacion']` | Fallos múltiples |

## Análisis AST y composición (solo texto de aula)

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `sa.analizar(sa.FUENTE)` | `[]` | Fuente del ZIP |
| `sa.analizar('breakpoint()')` | `[{'regla': 'LLAMADA', 'linea': 1}]` | Llamada prohibida por regla |
| `sa.analizar("x='breakpoint()'")` | `[]` | Literal no es llamada |
| `sa.analizar('import socket')` | `[{'regla': 'IMPORT', 'linea': 1}]` | Import no previsto |
| `sa.analizar('from subprocess import PIPE')` | `[{'regla': 'IMPORT', 'linea': 1}]` | ImportFrom no previsto |
| `sa.analizar('def foo(')` | `[{'regla': 'SINTAXIS', 'linea': 0}]` | Sintaxis inválida |
| `sa.analizar('x=1\nbreakpoint()')` | `[{'regla': 'LLAMADA', 'linea': 2}]` | Localización por línea |
| `rechazo(sa.analizar,' '*4097)` | `'ValueError'` | Límite de fuente |
| `sc.validar(sc.LOCK)` | `[]` | Lock sintético |
| `sc.comparar(sc.LOCK,sc.AVISOS,True)` | `{'estado': 'SIN_COINCIDENCIAS_EN_FIXTURE', 'hallazgos': []}` | Sin coincidencia en fixture |
| `sc.comparar(sc.LOCK,sc.AVISOS,False)` | `{'estado': 'SIN_DATOS_VIGENTES', 'hallazgos': []}` | Sin datos vigentes |
| `sc.comparar({**sc.LOCK,'lab-util':{**sc.LOCK['lab-util'],'version':'1.1.0'}},sc.AVISOS,True)` | `{'estado': 'HALLAZGOS', 'hallazgos': ['LAB-001']}` | Coincidencia LAB-001 |
| `sc.comparar({**sc.LOCK,'lab-parser':{**sc.LOCK['lab-parser'],'version':'1.9.0'}},sc.AVISOS,True)` | `{'estado': 'HALLAZGOS', 'hallazgos': ['LAB-002']}` | Coincidencia LAB-002 |
| `sc.validar({**sc.LOCK,'lab-util':{**sc.LOCK['lab-util'],'version':'~1.2'}})` | `['lab-util']` | No versión exacta |
| `sc.validar({**sc.LOCK,'lab-util':{**sc.LOCK['lab-util'],'sha256':'x'}})` | `['lab-util']` | Digest inválido |
| `sc.validar({'otro':sc.LOCK['lab-util']})` | `['otro']` | Nombre fuera del espacio ficticio |

## Inventario y ZIP

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `[c['nombre'] for c in inv['componentes']]` | `['lab-parser', 'lab-util']` | Directa e indirecta |
| `inv['dependencias']` | `[{'de': 'app', 'a': ['lab-util']}, {'de': 'lab-parser', 'a': []}, {'de': 'lab-util', 'a': ['lab-parser']}]` | Aristas declaradas |
| `sb.conciliar(inv,sc.LOCK,sb.GRAFO)` | `True` | Consistencia |
| `sb.conciliar({**inv,'componentes':inv['componentes'][:1]},sc.LOCK,sb.GRAFO)` | `False` | Inventario incompleto |
| `rechazo(sb.construir,sc.LOCK,{**sb.GRAFO,'lab-util':()})` | `'ValueError'` | Desconexión |
| `rechazo(sb.construir,sc.LOCK,{**sb.GRAFO,'app':('otro',)})` | `'ValueError'` | Arista ajena |
| `rechazo(sb.construir,sc.LOCK,{**sb.GRAFO,'app':('lab-util','lab-util')})` | `'ValueError'` | Arista repetida |
| `sorted(f)` | `['README.txt', 'app.py', 'deps.json', 'sbom.json']` | Lista cerrada de archivos |
| `len(z)` | `1049` | Tamaño ZIP |
| `ar.sha(z)` | `'0fd44e625e3b6773eaef11ac1ee5c0fee8c416af7122cea5355a6bdbe6c01163'` | Digest de bytes |
| `z==ar.construir_zip(f)` | `True` | Repetibilidad |
| `z==ar.construir_zip(dict(reversed(list(f.items()))))` | `True` | Orden de diccionario no altera build |
| `ar.comprobar(z,ar.manifiesto(f))` | `True` | Miembros esperados |
| `ar.comprobar(z,ar.manifiesto({**f,'README.txt':b'otro'}))` | `False` | Contenido cambiado |
| `ar.comprobar(b'no zip',ar.manifiesto(f))` | `False` | Formato inválido |
| `rechazo(ar.construir_zip,{**f,'otro.txt':b'x'})` | `'ValueError'` | Nombre no permitido |
| `rechazo(ar.construir_zip,{**f,'README.txt':b'x'*8193})` | `'ValueError'` | Miembro demasiado grande |
| `ar.sha(f['app.py'])` | `'99b9c60db83a34e6901e741f06f644f6305501aeb9a2bb1c4ccf1fea5d48bf6a'` | Huella de fuente analizada |
| `ar.sha(f['deps.json'])` | `'09ca7262537ad129bc7ed14e7e7e18ece661cf2048ff8e23909782601ca5732d'` | Identidad de los metadatos lock |
| `ar.sha(f['sbom.json'])` | `'861f65004674c3764a4303d1aa9ff46c5317d9d29d2c7baa472c030594582d01'` | Identidad de inventario simplificado |

## Procedencia y plan

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `declaracion['builder']` | `'builder-lab-v1'` | Nombre simbólico de builder |
| `declaracion['subject']` | `'0fd44e625e3b6773eaef11ac1ee5c0fee8c416af7122cea5355a6bdbe6c01163'` | Digest de salida |
| `declaracion['fuentes']` | `'47670507d10af95314f3de043d1c9c65ca7afe408baac1da7230deb674d81bb1'` | Digest del manifiesto |
| `po.verificar(declaracion,f,z)` | `True` | Consistencia verificada |
| `po.verificar({**declaracion,'builder':'otro'},f,z)` | `False` | Builder diferente |
| `po.verificar({**declaracion,'subject':'0'*64},f,z)` | `False` | Subject diferente |
| `po.verificar(declaracion,{**f,'README.txt':b'otro'},z)` | `False` | Fuente diferente |
| `po.ejemplo()['autenticada']` | `False` | No evidencia de autenticidad |
| `ci.revisar(ci.PLAN)` | `[]` | Plan de ejemplo |
| `ci.revisar({})` | `['jobs']` | Jobs ausentes |
| `ci.revisar(plan('verify',permisos=['contents:write']))` | `['verify:permisos']` | Permiso fuera de contrato |
| `ci.revisar(plan('build',confianza='externa'))` | `['build:confianza']` | Etiqueta de confianza discordante |
| `ci.revisar(plan('gate',deps=['verify']))` | `['gate:dependencias']` | Dependencia distinta |
| `ci.revisar(plan('build',acciones=['fixture/accion@v1']))` | `['build:pin']` | Referencia móvil |
| `ci.revisar(plan('build',acciones=['fixture/accion@'+'a'*40]))` | `[]` | Forma de SHA (no acción real) |

## Compuerta y decisión

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `gate()` | `'REVISION_HUMANA'` | Revisión humana |
| `gate(ap=True)` | `'CANDIDATO_SIMBOLICO'` | Aprobación simbólica |
| `gate(art='c'*64)` | `'ARTEFACTO_DISTINTO'` | Artefacto distinto |
| `gate(rev='c'*64)` | `'ARTEFACTO_DISTINTO'` | Revisión distinta |
| `gate(art='x')` | `'IDENTIDAD_INVALIDA'` | Identidad inválida |
| `gate(es=e[:-1])` | `'COBERTURA_INCOMPLETA'` | Control ausente |
| `gate(es=e+[e[0]])` | `'COBERTURA_INCOMPLETA'` | Control repetido |
| `gate(es=[replace(e[0],artefacto='c'*64)]+e[1:])` | `'EVIDENCIA_DISTINTA'` | Evidencia de otro artefacto |
| `gate(es=[replace(e[0],resultado='FALLA')]+e[1:])` | `'DETENER'` | Detener |
| `gate(es=[replace(e[0],resultado='BLOQUEADO')]+e[1:],ap=True)` | `'PENDIENTE'` | Pendiente aunque se declare aprobación |
| `de.decidir(de.Ventana(200,1,150,True),True,True)` | `'CANDIDATO_CONTINUAR'` | Candidato canary |
| `de.decidir(de.Ventana(100,1,250,True),True,True)` | `'CANDIDATO_CONTINUAR'` | Frontera de umbrales de aula |
| `de.decidir(de.Ventana(100,2,250,True),True,True)` | `'REVISAR_REVERSIÓN'` | Error sobre umbral |
| `de.decidir(de.Ventana(100,0,251,True),True,True)` | `'REVISAR_REVERSIÓN'` | Latencia sobre umbral |
| `de.decidir(de.Ventana(99,0,100,True),True,True)` | `'MUESTRA_INSUFICIENTE'` | Muestra insuficiente |
| `de.decidir(de.Ventana(100,0,100,False),True,True)` | `'DETENER'` | Aislamiento no negociable |
| `de.decidir(de.Ventana(100,0,100,True),False,True)` | `'NO_INICIAR'` | Incompatible |
| `de.decidir(de.Ventana(100,0,100,True),True,False)` | `'NO_INICIAR'` | Restore no comprobado |
| `rechazo(de.decidir,de.Ventana(1,2,10,True),True,True)` | `'ValueError'` | Contadores inválidos |
| `it.ejecutar()['trazabilidad']['pasa']` | `5` | Cinco de diez requisitos del modelo |
| `it.ejecutar()['controles']` | `{'dfd': 'PASA', 'trazabilidad': 'PENDIENTE', 'config': 'PASA', 'sast': 'PASA', 'sca': 'PASA', 'sbom': 'PASA', 'archivo': 'PASA', 'procedencia': 'BLOQUEADO', 'cicd': 'PASA', 'contrato': 'PASA'}` | Ocho controles pasan; dos no |
| `it.ejecutar()['gate']` | `'PENDIENTE'` | Pendiente |
| `it.ejecutar()['candidato_distinto']` | `'ARTEFACTO_DISTINTO'` | Candidato no coincide |
| `it.ejecutar()==it.ejecutar()` | `True` | Repetibilidad de modelo |

**88 expresiones verificadas.** No representan 88 controles independientes.
