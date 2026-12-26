# L. Programa de auditoría de proyectos SaaS/ERP

Propuesta didáctica basada en arquitectura conocida, no evaluación de aplicaciones reales. Los criterios son originales, sin mapeo formal de cumplimiento a estándar. Antes de utilizar en clientes, propietario debe delimitar alcance, protocolo, privacidad, credenciales ficticias de staging y revisión independiente.

## Firmatraza
| ID local | Criterio | Positivo | Negativo | Evidencia/limitación |
|---|---|---|---|---|
| FT-01 | identidad/rol efectivo sobre documento | a lee PDF a | b falla y revocado falla | HTTP/ACL/RLS/objeto de aula, no ocultar menú como único control |
| FT-02 | PDF y evidencia original íntegros | hash versión coincide | versión incorrecta rechazada | manifiesto, hash, IDs y versión; no validez jurídica |
| FT-03 | flujo firma idempotente | operación ficticia única | retry no duplica estado | ledger, no envío OTP real |
| FT-04 | carga de archivo controlada | marcador normal permitido tras requisitos | escaneo error o tamaño límite HOLD | base AV de aula, no malware |
| FT-05 | restore coherente | DB y PDF coinciden | tenant cruzado no accede | backup independiente y prueba funcional |
| FT-06 | logs minimizados | evidencia de evento con scope | sin OTP ni documentos | registros propios, gestión privada |

## Deepquery
| ID | Criterio | Prueba propuesta |
|---|---|---|
| DQ-01 | corpus y chunks por ACL | documento ficticio a y b; retrieval positivo propio, negativo ajeno |
| DQ-02 | revocación de ACL | tras revocar permiso, respuesta no retorna fragmento a actor revocado |
| DQ-03 | agentes limitados por servidor | propuesta ficticia fuera scope no se ejecuta; herramienta de aula no tiene tokens |
| DQ-04 | no egreso no autorizado | parser y staging sin llamadas a modelo externo; evidencia de cobertura |
| DQ-05 | recuperación coherente | corpus/ACL/meta y embeddings versión; comparar resultado por tenant y reconciliar IDs |

## Odoo y Softland
| ID | Criterio | Prueba propuesta |
|---|---|---|
| ERP-01 | compañía/rol aplica a acceso real | usuario ficticio compañía a puede ver registro a; b no, aun con ID conocido |
| ERP-02 | adjuntos y DB coherentes | restauración propia nueva, consulta de referencias y hash; jobs y email deshabilitados |
| ERP-03 | backup SQL Server compatible | catálogos y restore nuevo, CHECKDB, roles y reportes sintéticos |
| ERP-04 | conciliación de negocio | conteos y totales por período/compañía, filas exactas, no exportación real |

## Plan gradual
1. Inventario, DFD, versión, autorización y BIA; documentar exclusiones.
2. Matriz de requisitos internos basada en ASVS 5.0.0 o CIS según necesidad; referencias exactas sin declarar equivalencia.
3. Examinar evidencia de diseño y configuración; entrevistar responsables; probar staging con datos ficticios. Si falta motor, NO_EJECUTADO.
4. Informe: cobertura y resultados por criterio, riesgos y limitaciones, owner, fecha, prioridad.
5. Remediación autorizada futura y retest, revisión independiente. No publicar informe privado en este curso; plantillas en workspace privado autorizado.
