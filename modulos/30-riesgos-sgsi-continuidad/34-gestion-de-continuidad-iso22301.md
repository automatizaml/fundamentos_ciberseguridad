# 34 · Sistema de gestión de continuidad del negocio e ISO 22301

**Competencia:** integrar continuidad como capacidad gestionada, no documento de recuperación aislado.

ISO 22301:2019 establece requisitos para un sistema de gestión de continuidad del negocio (SGCN); tiene enmienda 2024 sobre acción climática. La ficha pública describe un sistema para prepararse, responder y recuperarse, mantenido y mejorado. Esta explicación es orientación original, no reproducción de requisitos normativos. La gestión de continuidad incluye disrupciones no cibernéticas, como energía, inmueble, proveedores, transporte, personas y cambios regulatorios. Su alcance puede coincidir parcialmente con SGSI; no son equivalentes.

## Integración razonable

| Elemento común | SGSI enfatiza | SGCN enfatiza | Evidencia integrada |
|---|---|---|---|
| contexto | seguridad de información | interrupción de actividades | alcance, interfaces |
| riesgo | CIA y objetivos | causas y resiliencia | escenarios/BIA |
| operación | controles de seguridad | estrategias y planes | procedimientos, recursos |
| desempeño | eficacia, incidentes | capacidad de respuesta | métricas, ensayos |
| mejora | correcciones y revisión | ejercicios y lecciones | acciones, retest |

Una empresa pequeña puede gestionar un programa común con políticas compartidas, un calendario y repositorio controlado, manteniendo criterios y pruebas específicos. No hay que crear duplicados para cada norma. Sin embargo, un backup validado como control del SGSI no necesariamente demuestra capacidad del proceso en SGCN. La diferencia está en la pregunta y alcance de evidencia.

## De BIA a capacidad

Se informa que proceso de nómina es crítico al cierre. El BIA establece completar operación mínima antes de determinado plazo. La estrategia define restaurar DB en sitio alternativo y procedimiento de aprobación; el BCP define quién reconcilia novedades y autorizaciones. Se ensaya con datos sintéticos, se detecta que solo una persona conoce conciliación, se establece suplencia y formación; retest comprueba actividad. Dirección revisa resultado y financia mejora. Esto es ciclo de gestión, no mera adquisición de hardware.

## Administración y revisión

Controlar versiones de planes, comunicación y ejercicios; validar cambios de dependencias; definir indicadores de recuperación, alcance y madurez de prácticas. Enmiendas de clima: considerar pertinencia en contexto y necesidades de partes interesadas (p. ej. interrupción por calor/energía o conectividad regional), documentar conclusión y revisar. No afirmar certificación de SGCN por disponer de BCP.

**Práctica:** crea matriz de requisitos de negocio, riesgos y planes sin copiar cláusulas ISO. Identifica qué evidencia sirve a ambos sistemas y qué prueba adicional se requiere. Consultar versión adquirida/licenciada si se persigue conformidad. Fuentes [ISO 22301](referencia/fuentes.md#r914), [enmienda](referencia/fuentes.md#r915).
