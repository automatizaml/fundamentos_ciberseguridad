# 32 · BCP, DRP, IRP y runbooks: documentos que se pueden ejecutar

**Competencia:** diseñar planes coherentes sin confundir respuesta a incidentes, continuidad y recuperación.

BCP (Business Continuity Plan) organiza cómo mantener procesos prioritarios y proteger resultados durante interrupción. DRP (Disaster Recovery Plan) describe recuperación de capacidades tecnológicas. IRP (Incident Response Plan) organiza detección, análisis, contención, respuesta y recuperación segura frente a incidentes, según contexto. Se solapan y coordinan: una caída por error de proveedor puede activar BCP/DRP sin incidente de confidencialidad; un incidente de exposición podría activar IRP sin caída. El módulo 27 profundiza IR.

## Arquitectura documental

| Documento | Decide | Entradas | Salida |
|---|---|---|---|
| Política continuidad | autoridad y criterios | estrategia/BIA | objetivos, gobierno |
| BIA | actividad prioritaria/tolerancia | entrevistas/datos | RTO/RPO/MBCO |
| BCP | alternativa de negocio y comunicación | BIA/escenario | operación mínima |
| DRP | restaurar capacidades | dependencias/backup | servicios verificados |
| Runbook | tarea concreta y verificaciones | plan y entorno | evidencia |
| IRP | respuesta segura y escalamiento | señal/incidente | resolución y lecciones |

Un runbook debe ser específico al ambiente y versión, en un repositorio privado autorizado cuando contenga información sensible. El libro usa instrucciones conceptuales ficticias, no credenciales ni dominios reales. Conviene disponer de una copia accesible si herramientas centrales fallan, con protección acorde a su sensibilidad.

## Ejemplo resuelto

DRP-01 de aula: 1) declarar y asignar encargado; 2) comprobar aislamiento y accesibilidad de copia verificada; 3) confirmar punto de recuperación conjunto; 4) restaurar dependencias en orden; 5) reconciliar datos; 6) validar pruebas positivas y negativas de negocio; 7) medir RTO/RPO/capacidad; 8) autorizar retorno; 9) monitorear; 10) documentar y cerrar. Cada paso tiene precondición, responsable, expected/observed y procedimiento de aborto. Si en paso 5 falta evidencia, no avanza por presión de tiempo; activar modo alternativo autorizado.

Un failback no es «volver a encender el antiguo servidor». Puede haber nuevas escrituras en sitio alterno; reconciliar o replicar de manera controlada, acordar punto de corte, evitar escritura concurrente no prevista, validar integridad y retorno. Un ensayo de failover sin retorno deja incertidumbre importante.

**Práctica:** construye [runbook](plantillas/10-runbook.csv) para escenario ficticio. Añade condición de no retorno por prueba de tenant y quién puede autorizar operación mínima. No ejecutes sobre infraestructura real.
