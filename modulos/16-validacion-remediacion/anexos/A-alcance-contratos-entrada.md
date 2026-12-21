# Anexo A — Alcance, oráculos, cobertura y entrada

[Índice](../README.md) · [Preparación](preparacion.py)

Ejecutar desde la raíz del módulo: `python3 -B -i anexos/preparacion.py`. Introducir cada expresión de forma independiente. Todos los resultados se evaluaron en Python 3.12.16/SQLite 3.55.0, con fixtures de aula. No hay IO de red, instalación ni datos reales. Las operaciones de cambio afectan exclusivamente objetos nuevos de memoria; los helper cierran las conexiones. En las tablas, ValueError e IntegrityError indican rechazo esperado, observado mediante rechazo().

## Alcance y ventanas

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `al.verificar(a,al.LAB,'leer',t,'lab-v2')` | `True` | Inicio incluido |
| `al.verificar(a,al.LAB,'leer',a.hasta,'lab-v2')` | `False` | Fin excluido |
| `al.verificar(a,al.LAB,'leer',t-timedelta(seconds=1),'lab-v2')` | `False` | Fuera de ventana |
| `al.verificar(a,al.LAB,'leer',a.hasta-timedelta(seconds=1),'lab-v2')` | `True` | Último segundo |
| `al.verificar(a,al.LAB,'retest',t,'lab-v2')` | `True` | Operación expresamente incluida |
| `al.verificar(a,al.LAB,'restaurar',t,'lab-v2')` | `False` | Operación fuera del permiso |
| `al.verificar(a,'otro','leer',t,'lab-v2')` | `False` | Objetivo distinto |
| `al.verificar(a,al.LAB,'leer',t,'lab-v3')` | `False` | Revisión distinta |
| `al.verificar(replace(a,aprobado=False),al.LAB,'leer',t,'lab-v2')` | `False` | Sin aprobación |
| `al.verificar(a,al.LAB,'leer',t.replace(tzinfo=None),'lab-v2')` | `False` | Hora ingenua |
| `al.verificar(replace(a,operaciones=frozenset({'leer','otra'})),al.LAB,'leer',t,'lab-v2')` | `False` | El conjunto de técnicas incluye una no reconocida |
| `a.hasta-a.desde` | `datetime.timedelta(seconds=3600)` | Duración calendaria de aula |

## Oráculos

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `co.evaluar(c,r)['veredicto']` | `'PASA'` | Todos los campos coinciden |
| `co.evaluar(c,replace(r,estado=200))['fallos']` | `['estado']` | Respuesta incorrecta |
| `co.evaluar(c,replace(r,cambios=1))['fallos']` | `['cambios']` | Integridad fallida |
| `co.evaluar(c,replace(r,eventos=0))['fallos']` | `['eventos']` | Falta evento |
| `co.evaluar(c,replace(r,campos=frozenset({'error','titulo'})))['fallos']` | `['campos']` | Respuesta contiene campo extra |
| `co.evaluar(c,None)['veredicto']` | `'NO_EJECUTADO'` | No ejecutado |
| `co.evaluar(c,replace(r,estado=503,eventos=0))['fallos']` | `['estado', 'eventos']` | Fallas múltiples |
| `co.evaluar(c,replace(r,cambios=1,eventos=2))['fallos']` | `['cambios', 'eventos']` | Cambio y evento inadecuados |
| `co.evaluar(replace(c,estado=200),r)['veredicto']` | `'FALLA'` | Oráculo diferente; no modificar retroactivamente |
| `co.evaluar(c,replace(r,campos=frozenset()))['fallos']` | `['campos']` | Campo requerido ausente |

## Métricas y denominadores

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `cv.medir(plan,obs)['plan']` | `5` | Universo fijo |
| `cv.medir(plan,obs)['ejecutados']` | `3` | Pases más fallas |
| `cv.medir(plan,obs)['bloqueado']` | `1` | Bloqueo no es ejecución |
| `cv.medir(plan,obs)['pendiente']` | `1` | Caso ausente |
| `cv.medir(plan,obs)['falla']` | `1` | Falla concluida |
| `cv.medir(plan,obs)['cobertura']` | `0.6` | E/P |
| `cv.medir(plan,obs)['pasa_sobre_ejecutados']` | `0.6666666666666666` | A/E |
| `cv.medir(plan,obs)['pasa_sobre_plan']` | `0.4` | A/P |
| `cv.medir([], {})['cobertura']` | `None` | Fracción indefinida |
| `cv.medir(['a'],{})['pasa_sobre_ejecutados']` | `None` | A/E indefinida |
| `cv.medir(plan+['f'],obs)['cobertura']` | `0.5` | Añadir caso sin ejecución |
| `cv.medir(plan,{**obs,'d':'PASA'})['cobertura']` | `0.8` | Resolver bloqueo |
| `cv.medir(plan,{**obs,'c':'PASA'})['pasa_sobre_plan']` | `0.6` | Corregir falla observada |
| `rechazo(cv.medir,['a','a'],{})` | `'ValueError'` | Duplicado |
| `rechazo(cv.medir,['a'],{'b':'PASA'})` | `'ValueError'` | Caso no planificado |
| `rechazo(cv.medir,['a'],{'a':'OK'})` | `'ValueError'` | Estado no admitido |

## Esquema, límites y Unicode

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `en.ejemplo()` | `{'id': 'D-1', 'titulo': 'Informe de gestión', 'version': 1}` | Entrada normal |
| `en.identificador('D-1')` | `'D-1'` | Identificador ASCII |
| `en.identificador('A'+'1'*15)` | `'A111111111111111'` | Frontera 16 caracteres |
| `rechazo(en.identificador,'A'+'1'*16)` | `'ValueError'` | Sobre límite |
| `rechazo(en.identificador,'d-1')` | `'ValueError'` | Alfabeto fuera de dominio |
| `rechazo(en.identificador,'')` | `'ValueError'` | Identificador ausente |
| `rechazo(en.identificador,True)` | `'ValueError'` | Tipo inválido |
| `en.texto('Café')` | `'Café'` | NFC |
| `len(en.texto('a'*80))` | `80` | Frontera exacta |
| `rechazo(en.texto,'a'*81)` | `'ValueError'` | Título demasiado largo |
| `rechazo(en.texto,' A')` | `'ValueError'` | Margen no aceptado |
| `rechazo(en.texto,'A ')` | `'ValueError'` | Margen final |
| `rechazo(en.texto,'')` | `'ValueError'` | Vacío |
| `rechazo(en.texto,1)` | `'ValueError'` | No cadena |
| `rechazo(en.texto,'A\nB')` | `'ValueError'` | Control |
| `rechazo(en.texto,'\ud800')` | `'ValueError'` | Sustituto Unicode |
| `rechazo(en.carga,b' '*1025)` | `'ValueError'` | Límite previo al parseo |
| `rechazo(en.carga,b'\xff')` | `'ValueError'` | UTF-8 inválido |
| `rechazo(en.carga,b'[]')` | `'ValueError'` | No objeto |
| `rechazo(en.carga,b'{}')` | `'ValueError'` | Campos faltantes |
| `rechazo(en.carga,b'{"id":"D-1","id":"D-2","titulo":"A","version":1}')` | `'ValueError'` | Clave duplicada |
| `rechazo(en.carga,b'{"id":"D-1","titulo":"A","version":true}')` | `'ValueError'` | Booleano |
| `rechazo(en.carga,b'{"id":"D-1","titulo":"A","version":1.0}')` | `'ValueError'` | Flotante |
| `rechazo(en.carga,b'{"id":"D-1","titulo":"A","version":0}')` | `'ValueError'` | Rango inferior |
| `rechazo(en.carga,b'{"id":"D-1","titulo":"A","version":1000001}')` | `'ValueError'` | Rango superior |
| `en.carga(b'{"id":"D-1","titulo":"A","version":1000000}')` | `{'id': 'D-1', 'titulo': 'A', 'version': 1000000}` | Límite superior |
| `rechazo(en.carga,b'{"id":"D-1","titulo":"A","version":NaN}')` | `'ValueError'` | Constante inválida |
| `rechazo(en.carga,b'{"id":"D-1","titulo":"A","version":1,"tenant":"B"}')` | `'ValueError'` | Campo ajeno |

**Total: 66 expresiones verificadas.**
