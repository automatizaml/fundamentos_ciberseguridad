# Anexo G — Arquitectura y evaluación de capacidades para una pyme tecnológica

[Índice](../README.md). Diseño hipotético, no auditoría de los proyectos del titular ni cotización. Seleccionar por capacidades verificadas, no lista comercial.

## 1. Matriz por capas

| Capacidad | Linux VPS/Docker | Windows/ERP | SaaS multi-tenant | Evidencia y límite |
|---|---|---|---|---|
| Inventario | Host, imagen, versión, owner | OS/servicio/compatibilidad | API, DB, storage, owner | Reconciliar baseline; no prueba seguridad |
| Telemetría | journal/FIM/agent | Security/Sysmon/agent | Decision audit, trace refs | Canario, reloj, schema, no datos privados |
| Prevención | Hardening M21/22/23 | EPP/políticas | RLS, auth, policy | Control negativo de autorización |
| Detección | EDR/SIEM según cobertura | EDR si soportado | Reglas negocio complementarias | Test positivo/negativo, health |
| Investigación | Metadatos y expediente | Metadatos de fuente | Tenant+session+actor | Scope, evidencia y revisión |
| CTI | Versiones/indicators relevantes | Versiones y advisory | Dependencias/exposure | Fuente, fecha, TLP, relevancia |
| Respuesta | Propuesta evaluada | Impacto continuidad | Scope tenant y owner | Aprobación, rollback y retest |
| Recuperación | Backup/restore | DB y servicio | Evidencia/original | Ensayo sin afectar producción |

## 2. Selección de plataforma y permisos

No se elige producto mediante "tiene EDR" únicamente. Verificar OS/kernel y arquitectura CPU, soporte de contenedores y servidores, impacto agente, salud de sensor, retención, exportabilidad, semántica de eventos y comportamiento offline. Portal central con SSO/MFA según entorno, RBAC por dispositivo/cliente, logs de cambios, playbooks separados y control de export; interfaz no sustituye backend ACL. Verificar si hay acciones de respuesta para plataforma específica, requisitos de permiso y conectividad, recuperación; no ejecutar acciones para demostrar potencia sin autorización. Valorar si stack Wazuh y otras fuentes cumplen requerimientos (no presume EDR completo), si EDR comercial aporta cobertura y soporte, y si XDR/servicio externo justifica integración adicional. Inventario de datos enviados y destinos según contrato, residencia y retención. Preguntar qué ocurre al terminar servicio: export de casos, evidencia y configuraciones; revocar agente/token según procedimiento autorizado, no desde aula.

## 3. Capacidad y turnos

Supuesto 40 alertas/día, dedup deja 10 episodios, 8 benignos a10min y 2 complejos a60min ⇒ 200min/día de investigación media idealizada. Añadir coordinación, learning, retest y guardias; una sola persona no garantiza atención durante noche/ausencia. Si mes tiene 20 días de atención, 4000min≈66,7h de investigación, sin picos. Si 40 alertas son 40 episodios, costo aumenta; medir calidad de agrupación y falsos negativos. En turno define tiempo de ack y mecanismo de escalamiento según impacto. Un evento crítico de autorización no debería esperar un umbral masivo. No prometer cifras de SLA sin pruebas ni contratar software por volumen bruto.

## 4. Detección progresiva

Fase 0 lectura de política/owner; Fase 1 esquema de eventos y canario; Fase 2 regla en fixtures; Fase 3 prueba de parser y motor en staging; Fase 4 revisión de scope y notificación al receptor privado de prueba; Fase 5 shadow autorizado; Fase 6 promoción controlada y monitoreo. Una regla sin negative y data source no es cobertura. Si fuente se pierde, abrir caso de observabilidad. En cada fase registrar versión, amenaza/hipótesis, fuente, resultados, limitaciones y rollback. Detección de permiso inesperado es un resultado de control, no obtener permisos ajenos. No automatizar bloquear usuarios por mera coincidencia de feed. Usar indicadores locales, no reputación de terceros con datos privados. Contrato de distribución CTI y consentimiento/autoridad cuando proceda.

## 5. Diseño de tres casos de negocio

**Firmatraza:** control de acceso a documento y cambios de política, integridad del expediente, correo/OTP sin token, continuidad de firma. Correlacionar fuentes por sesión/tenant; verificar resolución backend de tenant. Nunca añadir contenido al caso. **Deepquery:** tool decision, retrieval, egress previsto y calidad pipeline; logs no prompts ni embeddings. Correlación con traza, audit completo sin sampling de decisiones. **Odoo/Softland:** versión, eventos admin, cambios de rol, cron y backup; evitar nómina, no alterar DB/host. Selección sensor según compatibilidad. Para cada uno, identificar quién responde fuera de horario, qué decisión debe escalar, evidencia disponible y restauración probada.

## 6. Control de aceptación de adquisición

Solicitar demostración de prueba inocua sobre una VM propia autorizada y aislada, con evento de aula, ausencia de datos y control negativo de permisos, sin malware ni captura externa. El proveedor debe documentar campos, limitaciones de OS/licencia, costo y retención, disponibilidad del agente, impacto rendimiento y ruta de salida; revisar DPA/contrato y requisitos legales aplicables con responsable. Medir delay, coverage, false positives y tiempo de triage con mismos casos de fixture. No atribuir efectividad por publicidad. El gate local no valida proveedores; ver [staging](E-staging.md).
