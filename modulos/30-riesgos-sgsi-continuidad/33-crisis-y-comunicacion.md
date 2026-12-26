# 33 · Gestión de crisis, personas y comunicación verificable

**Competencia:** organizar decisiones durante una disrupción sin atribuir hechos no confirmados.

La respuesta técnica soluciona componentes; gestión de crisis coordina prioridades, decisiones, comunicación interna/externa, recursos y consecuencias para clientes. En incidentes complejos, una sola persona no debería alternar constantemente entre recuperación, atención de usuarios, comunicación y registro de evidencia. Define coordinador, responsables técnicos, negocio, asesoría jurídica cuando corresponda, comunicación y registro. En equipos pequeños, designa suplentes y turnos.

## Estado de situación (SITREP)

| Campo | Ejemplo ficticio |
|---|---|
| hora/corte | T+60 min simulado |
| confirmado | fixture de portal no disponible; copia DB accesible |
| desconocido | consistencia de objetos; alcance de impacto |
| decisión | mantener operaciones de firma suspendidas, activar soporte alterno |
| dueño/fecha | coordinador de aula; siguiente actualización T+90 |
| riesgos | posible incumplimiento del objetivo RTO; investigación pendiente |

No anunciar «no se perdieron datos» si solo se verificó que backup existe. No prometer fecha de reapertura sin evidencia. Comunica impacto conocido, acciones, próximos pasos y canal autorizado. No publiques detalles de seguridad innecesarios ni datos personales. La comunicación contractual y legal requiere revisar responsabilidades, hechos y plazos aplicables con fuentes vigentes; módulo 31 profundiza Chile. El libro no establece plazos legales universales ni reemplaza asesoría.

## Decisión bajo presión

Supón que restaurar desde una copia antigua puede cumplir RTO, pero exceder RPO y perder evidencia. El director debe conocer opciones, consecuencias y restricciones. Quizá la única operación mínima aceptable sea modo lectura de datos reconciliados. La presión comercial no justifica activar flujos que no cumplan integridad y autorización. Registro de decisiones preserva razón, quien autorizó, condiciones y nueva revisión; evita reconstruir retrospectivamente decisiones como si hubieran sido claras.

## Personas y resiliencia

Disponibilidad del equipo, descanso y reemplazo, escenarios de vacaciones o pérdida de conectividad. La disponibilidad 24x7 exige diseño de soporte realista, no obligación informal de respuesta de una persona. Los contactos en el repositorio son roles ficticios; un plan privado debe disponer de medios de contacto protegidos y validados. Un ejercicio debe permitir retirarse ante impacto real.

**Práctica:** redacta SITREP de tres actualizaciones usando solo hechos ficticios confirmados e información desconocida. Crea [registro de decisiones](plantillas/12-decisiones-crisis.csv); simula desacuerdo entre dueño de proceso y técnico y registra HOLD.
