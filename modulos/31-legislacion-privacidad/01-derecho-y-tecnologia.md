# 01 · De la seguridad técnica al cumplimiento: qué se protege y por qué

**Objetivo:** reconocer diferencias entre riesgo técnico, deber jurídico, compromiso contractual y decisión de diseño. No se requieren conocimientos previos de derecho.

Cuando se construye una plataforma documental o un sistema de RRHH, el problema no termina al evitar ataques. Un servicio puede cifrar perfectamente una base y, al mismo tiempo, recolectar una cantidad innecesaria de datos personales o reutilizarlos para una finalidad no prevista. También puede tener una política de privacidad correcta, pero permitir que un operador lea información de todos los clientes. La protección de datos, la ciberseguridad y el cumplimiento legal son disciplinas relacionadas y no intercambiables.

La Constitución Política de Chile reconoce el derecho a la vida privada, honra y protección de datos personales (art. 19 N°4). La protección de la información comprende entonces intereses de personas titulares, no solo patrimonio de la organización. Una operación legítima de nómina requiere acceso autorizado a información; impedir absolutamente todo acceso también incumpliría funcionalidad. Debemos diseñar para permitir lo necesario, impedir lo indebido y demostrar qué ocurrió.

## Cuatro preguntas

| Perspectiva | Pregunta | Producto verificable |
|---|---|---|
| Derecho | ¿qué norma y versión aplican a quién y cuándo? | matriz de aplicabilidad con fuente |
| Privacidad | ¿por qué tratamos estos datos y qué derechos afectan? | mapa de tratamiento, finalidad, licitud |
| Seguridad | ¿cómo protegemos datos y servicios? | controles y pruebas |
| Aseguramiento | ¿podemos demostrar diseño, operación y respuesta? | evidencia, responsables y revisión |

~~~mermaid
flowchart TD
 O[Objetivo legítimo y norma aplicable] --> P[Finalidad y datos necesarios]
 P --> R[Roles, riesgo y contrato]
 R --> C[Controles técnicos y organizativos]
 C --> E[Pruebas y evidencia]
 E --> D{Decisión autorizada}
 D -->|Brecha o incertidumbre| R
 D -->|Condiciones satisfechas| M[Monitoreo y revisión]
~~~

Un requisito legal puede ser un límite que no se puede compensar mediante ahorro de costos; véase módulo 30. Una certificación ISO no vuelve lícita toda recolección. Un contrato no crea atribuciones regulatorias. Una prueba técnica no determina por sí sola el valor probatorio de un documento. 

**Caso:** gestor de contratos necesita correo y documento para entregar copia. Un sistema de marketing desea utilizar el correo recopilado para firmas. La misma información y la misma empresa no implican finalidad compatible. Hay que examinar roles, legitimación, aviso, preferencias, restricciones y cambios técnicos. Si se decide excluir marketing, bloquear exportación a ese flujo con pruebas negativas.

**Trabajo:** toma un servicio hipotético, escribe objetivo, hecho, requisito, dueño, control, evidencia y pendiente. Si escribes «cumple porque usa AES», reformula. Fuente constitucional [R926](referencia/fuentes.md#r926). Este libro es material educativo y diseño de controles; no sustituye evaluación jurídica de hechos reales.
