# Registro de verificación — 20-12-2026

[Índice](README.md)

Entorno Linux x86_64, Python CPython 3.12.16, biblioteca estándar y SQLite 3.55.0, Bash. Ejecutados desde raíz del módulo; no se instaló ninguna dependencia ni se abrió conexión de red. Consultas de fuentes oficiales para redactar el contenido se realizaron separadamente de prácticas.

| Verificación | Resultado observado |
|---|---|
| 18 programas originales | iniciados individualmente; retorno cero final |
| 18 bloques guiados de laboratorio | aserciones ejecutadas |
| Suite unittest | 130 métodos, 0 fallas/errores/saltos |
| Matriz de política | 80 celdas en un método con oráculo declarado independientemente (5×4×4) |
| Integración | 12/12 contratos, respuestas y contenido, número y estado completo de filas, número y datos de eventos |
| Fallo operativo controlado | 503, 0 filas de documento modificadas, 0 eventos nuevos, transacción cerrada |
| Reintento posterior | 200, aprobado v3 |
| SQLite | FK compuesta, CHECK, clave tenant/id, CAS y rollback comprobados en memoria |
| Restauración | backup entre dos conexiones de memoria; integridad, FK, igualdad previa e independencia |
| Expediente | 3 DEMOSTRACION, decisión PENDIENTE; baseline simulado |
| A/B/C | 66+115+64=245 expresiones evaluadas |
| D | 87 comandos ejecutados individualmente |
| E | 20 referencias de plataforma no ejecutadas |
| F | 32 recetas de diagnóstico |
| Plantillas | 8 |

En la primera ejecución se detectó un error funcional de Python: la función responder usaba el nombre estado tanto para el parámetro de estado de respuesta como para un campo de negocio. Se renombró el parámetro status y se repitió la suite y el integrador. No corresponde a una vulnerabilidad probada. También se delimitó la excepción de fallo de aula como clase específica y se reforzó el oráculo para comparar contenido, fila exacta y evento, no solamente número de modificaciones.

```bash
python3 -B -m unittest discover -s tests -q
python3 -B codigo/integrador.py
python3 -B codigo/expediente.py
```

**Límites:** metodología y modelos didácticos; no se ha ejecutado un baseline inseguro, un servidor HTTP, autenticación real, cliente remoto, consulta de avisos, herramienta ofensiva, prueba de carga, carrera entre conexiones, RLS real, sistema de caché distribuido, protección de logs, backup persistente ni despliegue. La aplicación no integra los modelos de JSON completo, caché, cuotas ni idempotencia. RTO/RPO no medidos. La salida de retest depende de etiquetas de procedencia; no certifica autenticidad de un expediente. El manifiesto no firma. El ejemplo de cambio no autoriza operación real. Windows, macOS, CLI SQLite y consultas Git del anexo E no se ejecutaron. No se ha pilotado la estimación de horas.
