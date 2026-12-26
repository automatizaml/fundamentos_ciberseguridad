# 19. Correlación temporal y same_field

[Índice del módulo](README.md) · [Código relacionado](codigo/ventanas.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de correlación temporal y same_field. **Prerrequisito:** M24-M25 y las secciones anteriores.

Denegación aislada normal; repetición puede merecer triage. Agrupar IP NAT une usuarios; actor sin tenant mezcla clientes; request_id sin dedup reintentos. Definir hipótesis y alcance. Modelo sliding ordena timestamp/ID, dedup tenant+actor+id y conserva dentro seconds. t=0,10,20 ventana inclusiva20 hit,19 no. Sólo emite transición len(q)==n, no cooldown ni persistencia completa.

Wazuh same_field es campo dinámico, algoritmo no equivalente al código. 100261 frequency=3,timeframe=60,same_field=lab26.actor, if_matched_sid=100260. Verificar logtest sesión nueva y secuencias, luego manager. Dos actores diferentes no deben sumar tres de aula. Caso borde, expiración, reinicio de sesión. No inferir semántica a partir de un único match.

Multi-tenant requiere aislamiento real y binding tenant+actor antes de regla, no confiar payload externo. Output debe vincular eventos y ventana, retener evidencia subyacente al agrupar. No contar tres matches como tres incidentes. Revisar ventana según comportamiento negocio, no elegir arbitrariamente.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a ventanas.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R801 — [Wazuh 4.14 Rules Syntax](https://documentation.wazuh.com/4.14/user-manual/ruleset/ruleset-xml-syntax/rules.html). Campos, IDs, frecuencia y relaciones.
- R804 — [Wazuh 4.14 Testing decoders and rules](https://documentation.wazuh.com/4.14/user-manual/ruleset/testing.html). Logtest y sesiones.
