# 37 · SGSI: qué es, para qué sirve y cómo se relacionan las normas ISO

**Competencia:** entender la arquitectura de un sistema de gestión sin leer primero el lenguaje formal de una norma.

Un Sistema de Gestión de Seguridad de la Información (SGSI, ISMS) da a la organización una forma sistemática de dirigir, operar, medir, revisar y mejorar la protección de información en un alcance definido. No es un producto ni un conjunto fijo de aplicaciones. Un SGSI puede incluir firewall, control de acceso, formación, continuidad, documentación, gestión de proveedores y decisiones de riesgo. Lo que lo convierte en sistema es la relación trazable entre objetivos, riesgos, controles, evidencia y corrección, con dirección y responsabilidades.

## Familia de normas y diferencia de uso

| Referencia | Función en este libro | Qué no significa |
|---|---|---|
| ISO/IEC 27001:2022 + Amd 1:2024 | requisitos del SGSI; referencia para conformidad/certificación | no es un catálogo de implementación técnica detallada |
| ISO/IEC 27002:2022 | orientación para controles de seguridad | no es certificado de sistema independiente |
| ISO/IEC 27005:2022 | orientación sobre riesgos de información | no prescribe una sola ecuación o matriz |
| ISO 31000:2018 | principios y guía de gestión de riesgos general | no certificación de SGSI |
| ISO 22301:2019 + Amd 1:2024 | requisitos de sistema de gestión de continuidad | no equivale a ISO 27001 |
| NIST CSF 2.0:2024 | taxonomía de resultados y comunicación de seguridad | no sustituto de requisitos ISO |

Las fichas públicas y referencias primarias están en [fuentes](referencia/fuentes.md). Este libro desarrolla explicaciones originales, no copia requisitos, controles/numeración completa o texto protegido. Para una auditoría formal se necesita acceder a la versión aplicable de cada norma, sus enmiendas y criterios de certificación. Un mapeo local de controles no significa equivalencia normativa.

## Por qué gestionar y no solo implementar

Imagina un equipo que habilita backups, configura MFA y aplica parches porque un cliente los pidió. Sin propósito definido, ¿cómo sabe qué información cubrir, quién revisa los resultados y qué hacer al fallar? El SGSI convierte medidas aisladas en decisiones repetibles. Un nuevo empleado aprende qué acceso se autoriza; cambios reciben evaluación; proveedores tienen responsable; incidentes generan mejora; dirección considera riesgos pendientes y asigna recursos. Con el tiempo, la organización puede mostrar que no depende de la memoria de una persona.

Un SGSI que tiene decenas de políticas sin prácticas observables no entrega confianza. Otro que tiene herramientas excelentes pero no sabe quién acepta riesgos tampoco. La documentación debe ser proporcional: para una pyme, un registro coherente y procedimientos breves pueden ser mejores que una biblioteca de documentos genéricos, siempre que cubran requisitos aplicables y se ejecuten.

**Práctica:** dibuja la relación SGSI → objetivos → riesgos → controles → evidencias → revisión. Toma tres prácticas ya conocidas (RLS, backup, gestión de cuentas) y define cómo entran al ciclo. Consulta [ISO/IEC 27001](referencia/fuentes.md#r910), [27002](referencia/fuentes.md#r912), [27005](referencia/fuentes.md#r913).
