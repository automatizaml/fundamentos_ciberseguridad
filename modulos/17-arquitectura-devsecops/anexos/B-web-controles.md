# Anexo B — Origen, borde, DTO, tareas y segmentación

[Índice](../README.md) · [Preparación](preparacion.py)

Desde raíz del módulo, iniciar `python3 -B -i anexos/preparacion.py` e introducir las expresiones individualmente. Python 3.12.16, sin instalación, archivos de terceros o red; todos los objetos son de aula. La función rechazo muestra ValueError cuando se detecta una entrada fuera de contrato. La preparación construye un ZIP en memoria, nunca extrae/ejecuta archivos. No se consulta infraestructura.

## Orígenes y CORS simbólico

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `o.origen('https://app.lab.test')` | `('https', 'app.lab.test', 443)` | Puerto HTTPS efectivo |
| `o.origen('http://app.lab.test')` | `('http', 'app.lab.test', 80)` | Puerto HTTP efectivo |
| `o.origen('https://APP.lab.test:443')` | `('https', 'app.lab.test', 443)` | Normalización |
| `o.origen('https://app.lab.test:444')` | `('https', 'app.lab.test', 444)` | Puerto distinto |
| `o.origen('https://app.lab.test')==o.origen('https://app.lab.test:443')` | `True` | Equivalencia |
| `o.origen('http://app.lab.test')==o.origen('https://app.lab.test')` | `False` | Esquema distinto |
| `rechazo(o.origen,'https://app.lab.test/')` | `'ValueError'` | Path no pertenece a origen serializado de aula |
| `rechazo(o.origen,'https://app.lab.test?x=1')` | `'ValueError'` | Query fuera del contrato |
| `rechazo(o.origen,'https://app.lab.test#x')` | `'ValueError'` | Fragmento |
| `rechazo(o.origen,'https://nombre@app.lab.test')` | `'ValueError'` | Userinfo |
| `rechazo(o.origen,' https://app.lab.test')` | `'ValueError'` | Espacio |
| `rechazo(o.origen,'https://app.lab.test:0')` | `'ValueError'` | Puerto inválido |
| `rechazo(o.origen,'https://app.lab.test:99999')` | `'ValueError'` | Puerto fuera de rango |
| `rechazo(o.origen,'null')` | `'ValueError'` | Origen opaco fuera del modelo |
| `o.cors('https://app.lab.test','GET')` | `{'Access-Control-Allow-Origin': 'https://app.lab.test', 'Vary': 'Origin'}` | Permiso CORS simple |
| `o.cors('https://app.lab.test','POST',('Content-Type',),True)` | `{'Access-Control-Allow-Origin': 'https://app.lab.test', 'Vary': 'Origin', 'Access-Control-Allow-Credentials': 'true'}` | Credenciales y cabecera de aula |
| `o.cors('https://app.lab.test','POST',('x-lab-request',))` | `{'Access-Control-Allow-Origin': 'https://app.lab.test', 'Vary': 'Origin'}` | Cabecera reconocida |
| `o.cors('https://app.lab.test','POST',('otra',))` | `None` | Cabecera no autorizada |
| `o.cors('https://app.lab.test','PUT')` | `None` | Método no autorizado |
| `o.cors('http://app.lab.test','GET')` | `None` | Esquema distinto |
| `o.cors('https://app.lab.test:444','GET')` | `None` | Puerto distinto |
| `o.cors('https://otro.lab.test','GET')` | `None` | Otro origen |
| `o.cors('null','GET')` | `None` | Origen opaco rechazado |

## Contexto del borde

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `p.contexto(p.EDGE)` | `{'scheme': 'https', 'host': 'app.lab.test', 'root_path': '/portal'}` | Salto confiable simbólico |
| `p.url_publica(p.EDGE,'/inicio')` | `'https://app.lab.test/portal/inicio'` | URL externa con prefijo |
| `p.url_publica(p.EDGE,'/salud')` | `'https://app.lab.test/portal/salud'` | Otra ruta autorizada |
| `p.url_publica(p.EDGE,'/otra')` | `None` | Fuera de lista |
| `p.contexto(replace(p.EDGE,peer='directo'))` | `None` | Peer distinto |
| `p.contexto(replace(p.EDGE,scheme='http'))` | `None` | Esquema ajeno |
| `p.contexto(replace(p.EDGE,host='otro.lab.test'))` | `None` | Host ajeno |
| `p.contexto(replace(p.EDGE,prefijo='/otro'))` | `None` | Prefijo ajeno |

## DTO

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `pr.proyectar(pr.REGISTRO,'publico')` | `{'id': 'D-1', 'estado': 'aprobado'}` | Forma mínima de aula |
| `pr.proyectar(pr.REGISTRO,'vista')` | `{'id': 'D-1', 'estado': 'aprobado', 'titulo': 'Informe A'}` | Título en vista |
| `pr.proyectar(pr.REGISTRO,'otro')` | `None` | Perfil no reconocido |
| `pr.proyectar({**pr.REGISTRO,'nuevo':'ficticio'},'publico')` | `{'id': 'D-1', 'estado': 'aprobado'}` | Campo nuevo no se propaga |
| `'cuerpo' in pr.proyectar(pr.REGISTRO,'vista')` | `False` | Exclusión por lista positiva |
| `'referencia_clave' in pr.proyectar(pr.REGISTRO,'vista')` | `False` | Referencia no transferida |
| `rechazo(pr.proyectar,{'id':'D-1'},'publico')` | `'ValueError'` | Campo requerido ausente |
| `rechazo(pr.proyectar,{**pr.REGISTRO,'id':1},'publico')` | `'ValueError'` | Tipo incorrecto |

## Trabajo asíncrono

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `ct.crear('AUTOR-A','A','D-1','resumir')` | `Tarea(id='T-1', actor='AUTOR-A', tenant='A', recurso='D-1', accion='resumir')` | Contexto autorizado |
| `ct.crear('AUTOR-A','A','D-2','resumir')` | `None` | Recurso fuera del ámbito |
| `ct.crear('AUTOR-A','B','D-1','resumir')` | `None` | Tenant discordante |
| `ct.crear('AUTOR-B','B','D-1','resumir')` | `Tarea(id='T-1', actor='AUTOR-B', tenant='B', recurso='D-1', accion='resumir')` | Homónimo en B |
| `ct.crear('AUTOR-B','B','D-2','resumir')` | `Tarea(id='T-1', actor='AUTOR-B', tenant='B', recurso='D-2', accion='resumir')` | Recurso B |
| `ct.crear('BAJA-A','A','D-1','resumir')` | `None` | Actor inactivo |
| `ct.crear('AUTOR-A','A','D-1','otra')` | `None` | Acción no asignada |
| `ct.crear('OTRO','A','D-1','resumir')` | `None` | Actor desconocido |
| `ct.verificar(t)` | `True` | Contexto actual válido |
| `ct.verificar(t,ids_baja)` | `False` | Autoridad revocada |
| `ct.verificar(replace(t,tenant='B'))` | `False` | Ámbito cambiado |
| `ct.verificar(replace(t,recurso='D-2'))` | `False` | Recurso cambiado |
| `ct.verificar(None)` | `False` | Sin tarea válida |

## Matriz de comunicaciones directas

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `sg.permitido('browser','edge','https')` | `True` | Regla prevista F01 |
| `sg.permitido('edge','web','https')` | `True` | Regla prevista F02 |
| `sg.permitido('web','api','https')` | `True` | Regla prevista F03 |
| `sg.permitido('api','db','sql-tls')` | `True` | Regla prevista F04 |
| `sg.permitido('api','cola','tls')` | `True` | Regla prevista F05 |
| `sg.permitido('cola','worker','tls')` | `True` | Regla prevista F06 |
| `sg.permitido('worker','db','sql-tls')` | `True` | Regla prevista F07 |
| `sg.permitido('repo','ci','https')` | `True` | Regla prevista F08 |
| `sg.permitido('ci','registry','https')` | `True` | Regla prevista F09 |
| `sg.permitido('registry','release','https')` | `True` | Regla prevista F10 |
| `sg.permitido('edge','browser','https')` | `False` | Inicio inverso de F01 (no respuesta de conexión) |
| `sg.permitido('web','edge','https')` | `False` | Inicio inverso de F02 (no respuesta de conexión) |
| `sg.permitido('api','web','https')` | `False` | Inicio inverso de F03 (no respuesta de conexión) |
| `sg.permitido('db','api','sql-tls')` | `False` | Inicio inverso de F04 (no respuesta de conexión) |
| `sg.permitido('cola','api','tls')` | `False` | Inicio inverso de F05 (no respuesta de conexión) |
| `sg.permitido('worker','cola','tls')` | `False` | Inicio inverso de F06 (no respuesta de conexión) |
| `sg.permitido('db','worker','sql-tls')` | `False` | Inicio inverso de F07 (no respuesta de conexión) |
| `sg.permitido('ci','repo','https')` | `False` | Inicio inverso de F08 (no respuesta de conexión) |
| `sg.permitido('registry','ci','https')` | `False` | Inicio inverso de F09 (no respuesta de conexión) |
| `sg.permitido('release','registry','https')` | `False` | Inicio inverso de F10 (no respuesta de conexión) |
| `sg.permitido('browser','db','sql-tls')` | `False` | Sin acceso directo |
| `sg.permitido('web','api','http')` | `False` | Canal diferente |
| `sg.permitido('otro','api','https')` | `False` | Nodo desconocido |
| `sg.permitido('api','api','https')` | `False` | Sin autoarista |
| `sg.auditar(sg.REGLAS)` | `{'faltantes': [], 'sobrantes': []}` | Consistencia del diseño base |
| `sg.auditar(sg.REGLAS-{('web','api','https')})` | `{'faltantes': [('web', 'api', 'https')], 'sobrantes': []}` | Regla faltante |
| `sg.auditar(sg.REGLAS&#124;{('browser','db','sql-tls')})` | `{'faltantes': [], 'sobrantes': [('browser', 'db', 'sql-tls')]}` | Regla sobrante |

**79 expresiones verificadas.** No representan 79 controles independientes.
