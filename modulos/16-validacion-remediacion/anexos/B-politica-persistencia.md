# Anexo B — Matriz de autorización, SQL y transacción

[Índice](../README.md) · [Preparación](preparacion.py)

Ejecutar desde la raíz del módulo: `python3 -B -i anexos/preparacion.py`. Introducir cada expresión de forma independiente. Todos los resultados se evaluaron en Python 3.12.16/SQLite 3.55.0, con fixtures de aula. No hay IO de red, instalación ni datos reales. Las operaciones de cambio afectan exclusivamente objetos nuevos de memoria; los helper cierran las conexiones. En las tablas, ValueError e IntegrityError indican rechazo esperado, observado mediante rechazo().

## Matriz de política (80 decisiones)

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `pe.permitido(s['ANA'],replace(doc,estado='borrador'),'leer')` | `True` | ANA / borrador / leer |
| `pe.permitido(s['ANA'],replace(doc,estado='borrador'),'enviar')` | `True` | ANA / borrador / enviar |
| `pe.permitido(s['ANA'],replace(doc,estado='borrador'),'aprobar')` | `False` | ANA / borrador / aprobar |
| `pe.permitido(s['ANA'],replace(doc,estado='borrador'),'archivar')` | `False` | ANA / borrador / archivar |
| `pe.permitido(s['ANA'],replace(doc,estado='revision'),'leer')` | `True` | ANA / revision / leer |
| `pe.permitido(s['ANA'],replace(doc,estado='revision'),'enviar')` | `False` | ANA / revision / enviar |
| `pe.permitido(s['ANA'],replace(doc,estado='revision'),'aprobar')` | `False` | ANA / revision / aprobar |
| `pe.permitido(s['ANA'],replace(doc,estado='revision'),'archivar')` | `False` | ANA / revision / archivar |
| `pe.permitido(s['ANA'],replace(doc,estado='aprobado'),'leer')` | `True` | ANA / aprobado / leer |
| `pe.permitido(s['ANA'],replace(doc,estado='aprobado'),'enviar')` | `False` | ANA / aprobado / enviar |
| `pe.permitido(s['ANA'],replace(doc,estado='aprobado'),'aprobar')` | `False` | ANA / aprobado / aprobar |
| `pe.permitido(s['ANA'],replace(doc,estado='aprobado'),'archivar')` | `False` | ANA / aprobado / archivar |
| `pe.permitido(s['ANA'],replace(doc,estado='archivado'),'leer')` | `True` | ANA / archivado / leer |
| `pe.permitido(s['ANA'],replace(doc,estado='archivado'),'enviar')` | `False` | ANA / archivado / enviar |
| `pe.permitido(s['ANA'],replace(doc,estado='archivado'),'aprobar')` | `False` | ANA / archivado / aprobar |
| `pe.permitido(s['ANA'],replace(doc,estado='archivado'),'archivar')` | `False` | ANA / archivado / archivar |
| `pe.permitido(s['BETO'],replace(doc,estado='borrador'),'leer')` | `False` | BETO / borrador / leer |
| `pe.permitido(s['BETO'],replace(doc,estado='borrador'),'enviar')` | `False` | BETO / borrador / enviar |
| `pe.permitido(s['BETO'],replace(doc,estado='borrador'),'aprobar')` | `False` | BETO / borrador / aprobar |
| `pe.permitido(s['BETO'],replace(doc,estado='borrador'),'archivar')` | `False` | BETO / borrador / archivar |
| `pe.permitido(s['BETO'],replace(doc,estado='revision'),'leer')` | `True` | BETO / revision / leer |
| `pe.permitido(s['BETO'],replace(doc,estado='revision'),'enviar')` | `False` | BETO / revision / enviar |
| `pe.permitido(s['BETO'],replace(doc,estado='revision'),'aprobar')` | `True` | BETO / revision / aprobar |
| `pe.permitido(s['BETO'],replace(doc,estado='revision'),'archivar')` | `False` | BETO / revision / archivar |
| `pe.permitido(s['BETO'],replace(doc,estado='aprobado'),'leer')` | `True` | BETO / aprobado / leer |
| `pe.permitido(s['BETO'],replace(doc,estado='aprobado'),'enviar')` | `False` | BETO / aprobado / enviar |
| `pe.permitido(s['BETO'],replace(doc,estado='aprobado'),'aprobar')` | `False` | BETO / aprobado / aprobar |
| `pe.permitido(s['BETO'],replace(doc,estado='aprobado'),'archivar')` | `True` | BETO / aprobado / archivar |
| `pe.permitido(s['BETO'],replace(doc,estado='archivado'),'leer')` | `False` | BETO / archivado / leer |
| `pe.permitido(s['BETO'],replace(doc,estado='archivado'),'enviar')` | `False` | BETO / archivado / enviar |
| `pe.permitido(s['BETO'],replace(doc,estado='archivado'),'aprobar')` | `False` | BETO / archivado / aprobar |
| `pe.permitido(s['BETO'],replace(doc,estado='archivado'),'archivar')` | `False` | BETO / archivado / archivar |
| `pe.permitido(s['CLARA'],replace(doc,estado='borrador'),'leer')` | `False` | CLARA / borrador / leer |
| `pe.permitido(s['CLARA'],replace(doc,estado='borrador'),'enviar')` | `False` | CLARA / borrador / enviar |
| `pe.permitido(s['CLARA'],replace(doc,estado='borrador'),'aprobar')` | `False` | CLARA / borrador / aprobar |
| `pe.permitido(s['CLARA'],replace(doc,estado='borrador'),'archivar')` | `False` | CLARA / borrador / archivar |
| `pe.permitido(s['CLARA'],replace(doc,estado='revision'),'leer')` | `False` | CLARA / revision / leer |
| `pe.permitido(s['CLARA'],replace(doc,estado='revision'),'enviar')` | `False` | CLARA / revision / enviar |
| `pe.permitido(s['CLARA'],replace(doc,estado='revision'),'aprobar')` | `False` | CLARA / revision / aprobar |
| `pe.permitido(s['CLARA'],replace(doc,estado='revision'),'archivar')` | `False` | CLARA / revision / archivar |
| `pe.permitido(s['CLARA'],replace(doc,estado='aprobado'),'leer')` | `True` | CLARA / aprobado / leer |
| `pe.permitido(s['CLARA'],replace(doc,estado='aprobado'),'enviar')` | `False` | CLARA / aprobado / enviar |
| `pe.permitido(s['CLARA'],replace(doc,estado='aprobado'),'aprobar')` | `False` | CLARA / aprobado / aprobar |
| `pe.permitido(s['CLARA'],replace(doc,estado='aprobado'),'archivar')` | `False` | CLARA / aprobado / archivar |
| `pe.permitido(s['CLARA'],replace(doc,estado='archivado'),'leer')` | `False` | CLARA / archivado / leer |
| `pe.permitido(s['CLARA'],replace(doc,estado='archivado'),'enviar')` | `False` | CLARA / archivado / enviar |
| `pe.permitido(s['CLARA'],replace(doc,estado='archivado'),'aprobar')` | `False` | CLARA / archivado / aprobar |
| `pe.permitido(s['CLARA'],replace(doc,estado='archivado'),'archivar')` | `False` | CLARA / archivado / archivar |
| `pe.permitido(s['DANI'],replace(doc,estado='borrador'),'leer')` | `False` | DANI / borrador / leer |
| `pe.permitido(s['DANI'],replace(doc,estado='borrador'),'enviar')` | `False` | DANI / borrador / enviar |
| `pe.permitido(s['DANI'],replace(doc,estado='borrador'),'aprobar')` | `False` | DANI / borrador / aprobar |
| `pe.permitido(s['DANI'],replace(doc,estado='borrador'),'archivar')` | `False` | DANI / borrador / archivar |
| `pe.permitido(s['DANI'],replace(doc,estado='revision'),'leer')` | `False` | DANI / revision / leer |
| `pe.permitido(s['DANI'],replace(doc,estado='revision'),'enviar')` | `False` | DANI / revision / enviar |
| `pe.permitido(s['DANI'],replace(doc,estado='revision'),'aprobar')` | `False` | DANI / revision / aprobar |
| `pe.permitido(s['DANI'],replace(doc,estado='revision'),'archivar')` | `False` | DANI / revision / archivar |
| `pe.permitido(s['DANI'],replace(doc,estado='aprobado'),'leer')` | `False` | DANI / aprobado / leer |
| `pe.permitido(s['DANI'],replace(doc,estado='aprobado'),'enviar')` | `False` | DANI / aprobado / enviar |
| `pe.permitido(s['DANI'],replace(doc,estado='aprobado'),'aprobar')` | `False` | DANI / aprobado / aprobar |
| `pe.permitido(s['DANI'],replace(doc,estado='aprobado'),'archivar')` | `False` | DANI / aprobado / archivar |
| `pe.permitido(s['DANI'],replace(doc,estado='archivado'),'leer')` | `False` | DANI / archivado / leer |
| `pe.permitido(s['DANI'],replace(doc,estado='archivado'),'enviar')` | `False` | DANI / archivado / enviar |
| `pe.permitido(s['DANI'],replace(doc,estado='archivado'),'aprobar')` | `False` | DANI / archivado / aprobar |
| `pe.permitido(s['DANI'],replace(doc,estado='archivado'),'archivar')` | `False` | DANI / archivado / archivar |
| `pe.permitido(s['ELI'],replace(doc,estado='borrador'),'leer')` | `False` | ELI / borrador / leer |
| `pe.permitido(s['ELI'],replace(doc,estado='borrador'),'enviar')` | `False` | ELI / borrador / enviar |
| `pe.permitido(s['ELI'],replace(doc,estado='borrador'),'aprobar')` | `False` | ELI / borrador / aprobar |
| `pe.permitido(s['ELI'],replace(doc,estado='borrador'),'archivar')` | `False` | ELI / borrador / archivar |
| `pe.permitido(s['ELI'],replace(doc,estado='revision'),'leer')` | `False` | ELI / revision / leer |
| `pe.permitido(s['ELI'],replace(doc,estado='revision'),'enviar')` | `False` | ELI / revision / enviar |
| `pe.permitido(s['ELI'],replace(doc,estado='revision'),'aprobar')` | `False` | ELI / revision / aprobar |
| `pe.permitido(s['ELI'],replace(doc,estado='revision'),'archivar')` | `False` | ELI / revision / archivar |
| `pe.permitido(s['ELI'],replace(doc,estado='aprobado'),'leer')` | `False` | ELI / aprobado / leer |
| `pe.permitido(s['ELI'],replace(doc,estado='aprobado'),'enviar')` | `False` | ELI / aprobado / enviar |
| `pe.permitido(s['ELI'],replace(doc,estado='aprobado'),'aprobar')` | `False` | ELI / aprobado / aprobar |
| `pe.permitido(s['ELI'],replace(doc,estado='aprobado'),'archivar')` | `False` | ELI / aprobado / archivar |
| `pe.permitido(s['ELI'],replace(doc,estado='archivado'),'leer')` | `False` | ELI / archivado / leer |
| `pe.permitido(s['ELI'],replace(doc,estado='archivado'),'enviar')` | `False` | ELI / archivado / enviar |
| `pe.permitido(s['ELI'],replace(doc,estado='archivado'),'aprobar')` | `False` | ELI / archivado / aprobar |
| `pe.permitido(s['ELI'],replace(doc,estado='archivado'),'archivar')` | `False` | ELI / archivado / archivar |

## Fronteras de política y flujo

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `pe.permitido(pe.Sujeto('ANA','A','revisor'),doc,'aprobar')` | `False` | Separación de funciones |
| `pe.permitido(replace(s['BETO'],activo=False),doc,'aprobar')` | `False` | Revocación |
| `pe.permitido(replace(s['BETO'],rol='otro'),doc,'aprobar')` | `False` | Rol desconocido |
| `pe.permitido(s['BETO'],replace(doc,estado='otro'),'aprobar')` | `False` | Estado desconocido |
| `pe.permitido(s['BETO'],doc,'otra')` | `False` | Acción desconocida |
| `fl.decidir(s['BETO'],doc,'aprobar',2,2)` | `(200, 'aprobado')` | Precondiciones correctas |
| `fl.decidir(s['BETO'],doc,'aprobar',1,2)` | `(409, None)` | Versión anterior |
| `fl.decidir(s['BETO'],doc,'aprobar',True,2)` | `(400, None)` | Tipo inválido |
| `fl.decidir(s['CLARA'],doc,'aprobar',1,2)` | `(404, None)` | Permiso antes que versión |
| `fl.decidir(s['ANA'],replace(doc,estado='borrador'),'enviar',1,1)` | `(200, 'revision')` | Transición inicial |
| `fl.decidir(s['BETO'],replace(doc,estado='aprobado'),'archivar',3,3)` | `(200, 'archivado')` | Transición final |
| `fl.decidir(s['BETO'],replace(doc,estado='borrador'),'aprobar',1,1)` | `(404, None)` | No salto de estado |

## SQLite y respuestas

| Expresión | Resultado observado | Interpretación |
|---|---|---|
| `buscar('A','D-1')` | `('D-1', 'A', 'Informe A', 'borrador', 1)` | Identidad A más id |
| `buscar('B','D-1')` | `('D-1', 'B', 'Informe B', 'aprobado', 1)` | Id homónimo B |
| `buscar('A','D-2')` | `None` | Ausencia en el ámbito |
| `buscar('B','D-2')` | `('D-2', 'B', 'Informe B2', 'borrador', 1)` | Documento existente en B |
| `cascada()` | `[True, False]` | CAS primera modificación y repetición |
| `identidad_fk()` | `'IntegrityError'` | Propietario de otro ámbito rechazado por FK |
| `escenario([('CLARA','D-1','leer')])['respuestas']` | `[(404, {'error': 'no disponible'})]` | Denegación de borrador |
| `escenario([('ANA','D-1','leer')])['respuestas']` | `[(200, {'id': 'D-1', 'titulo': 'Informe A', 'estado': 'borrador', 'version': 1})]` | Acceso propietario |
| `escenario([('ANA','D-2','leer')])['respuestas']` | `[(404, {'error': 'no disponible'})]` | Ausencia en A |
| `escenario([('DANI','D-1','leer')])['respuestas']` | `[(200, {'id': 'D-1', 'titulo': 'Informe B', 'estado': 'aprobado', 'version': 1})]` | Respuesta propia de B |
| `escenario([('ANA','D-1','enviar',1)])['estado']` | `[('A', 'D-1', 'revision', 2), ('B', 'D-1', 'aprobado', 1), ('B', 'D-2', 'borrador', 1)]` | Cambio de fila A, B intacto |
| `escenario([('ANA','D-1','enviar',1)])['eventos']` | `['permitido']` | Evento de éxito |
| `escenario([('CLARA','D-1','leer')])['eventos']` | `['denegado']` | Evento de denegación |
| `escenario([('ANA','D-1','enviar',1),('BETO','D-1','aprobar',1)])['respuestas']` | `[(200, {'id': 'D-1', 'estado': 'revision', 'version': 2}), (409, {'error': 'conflicto'})]` | Conflicto de versión |
| `escenario([('ANA','D-1','enviar',1),('BETO','D-1','aprobar',2,True)])['estado']` | `[('A', 'D-1', 'revision', 2), ('B', 'D-1', 'aprobado', 1), ('B', 'D-2', 'borrador', 1)]` | Rollback conserva revisión |
| `escenario([('ANA','D-1','enviar',1),('BETO','D-1','aprobar',2,True)])['eventos']` | `['permitido']` | Sin evento fantasma |
| `escenario([('ANA','D-1','enviar',1),('BETO','D-1','aprobar',2,True)])['transaccion']` | `False` | Sin transacción abierta |
| `escenario([('ANA','D-1','enviar',1),('BETO','D-1','aprobar',2)])['estado']` | `[('A', 'D-1', 'aprobado', 3), ('B', 'D-1', 'aprobado', 1), ('B', 'D-2', 'borrador', 1)]` | Aprobación confirmada |
| `escenario([('ANA','D-1','enviar',1),('BETO','D-1','aprobar',2),('CLARA','D-1','leer')])['respuestas'][-1]` | `(200, {'id': 'D-1', 'titulo': 'Informe A', 'estado': 'aprobado', 'version': 3})` | Lector legítimo |
| `escenario([('ANA','D-1','enviar',1),('BETO','D-1','aprobar',2),('BETO','D-1','archivar',3)])['estado']` | `[('A', 'D-1', 'archivado', 4), ('B', 'D-1', 'aprobado', 1), ('B', 'D-2', 'borrador', 1)]` | Archivo y versión final |
| `escenario([('ELI','D-1','leer')])['respuestas']` | `[(404, {'error': 'no disponible'})]` | Actor inactivo |
| `escenario([('ANA','d-1','leer')])['respuestas']` | `[(400, {'error': 'entrada'})]` | Error de entrada |
| `escenario([('ANA','D-1','enviar',True)])['respuestas']` | `[(400, {'error': 'entrada'})]` | Tipo versión rechazado |

**Total: 115 expresiones verificadas.**
