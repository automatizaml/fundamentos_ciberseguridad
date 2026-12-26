# 41 · Arquitectura documental, política de seguridad, procedimientos y registros

**Competencia:** crear documentación mínima útil, gobernada por versión, criterios y evidencias.

La política expresa dirección y reglas; estándares internos concretan requisitos técnicos; procedimientos indican pasos y responsabilidades; registros muestran lo ocurrido. En SGSI, información documentada puede incluir distintos soportes. No hace falta burocracia excesiva, pero sí control para que versión vigente sea accesible a quien corresponde y protegida de modificación o acceso no autorizado.

## Jerarquía de documentos propuesta

~~~mermaid
flowchart TD
 P[Política aprobada] --> S[Estándares internos y criterios]
 S --> PR[Procedimientos y runbooks]
 PR --> R[Ejecuciones y registros de evidencia]
 R --> M[Métricas y revisión]
 M --> P
~~~

Una política de accesos puede declarar «solo mínimo necesario, aprobación identificable y baja oportuna». Un estándar fija lógica de roles y criterios de revisión; procedimiento describe alta/cambio/baja; evidencia de baja comprueba evento, autorizaciones, revocación y verificación. El procedimiento no expone contraseñas. Una norma externa de pago no debe copiarse al repositorio.

## Ejemplo de política breve (hipotética)

Propósito: proteger información y disponibilidad de servicio documental; alcance servicios y personas designados. Dirección aprueba objetivos, criterios de riesgo y recursos. Dueños de procesos identifican datos y riesgos, control owners diseñan y operan controles. Se requiere acceso mínimo, protección de copias, cambios autorizados, tratamiento de incidentes y evaluación de proveedores. Las excepciones requieren justificación, autoridad, vigencia y medidas compensatorias; no permiten ignorar requisitos obligatorios. Se evalúa eficacia y se actualiza ante cambios. La política entra en vigor tras aprobación real del titular; este ejemplo no es una política vigente.

## Control de versiones

Cada documento: ID, versión, dueño, aprobador, fecha vigencia, clasificación, próxima revisión, repositorio lógico y cambios. Evita coexistencia de instrucciones obsoletas sin señal. Mantener copias anteriores necesarias para reconstruir decisiones; define retención y disposición bajo requisitos aplicables. La evidencia puede tener datos personales o secretos; no publicarla. Registros de aprobación no deben depender solo de un campo que cualquiera modifica.

## Práctica

Completa [documentos](plantillas/17-documentos.csv). El validador [documentos](laboratorios/L32-documentos.md) detecta dos versiones vigentes o documento vencido. Añade política marco, estándar de backup y runbook, con dueños diferentes. Especifica cómo acceder a copia útil durante disrupción sin exponer información.
