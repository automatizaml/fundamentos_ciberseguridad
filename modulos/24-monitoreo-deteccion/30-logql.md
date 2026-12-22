# Lección 30 — LogQL: selectores, filtros, JSON, errores y métricas derivadas

[Índice](README.md) · [Anterior](29-loki.md) · [Siguiente](31-alloy.md)

## Desarrollo técnico

Selector stream, pipeline filtros linea/parser. Log query eventos, metric query muestras por stream. Ejemplos no ejecutados:
~~~logql
{env="lab",service="api"} |= "denied"
{env="lab",service="api"} | json | outcome="denied"
sum by(service) (count_over_time({env="lab",service="api"} | json | outcome="denied" | __error__="" [5m]))
sum by(service) (rate({env="lab",service="api"} | json | outcome="error" | __error__="" [5m]))
~~~
Substring puede detectar denied en texto ajeno a resultado; campo normalizado. Parser json extrae atributos; colisión/error parser. Metric query no tolera errores; filtrar __error__="" después de etapa fallida y medir inválidos aparte. Si filtrarlos sin contador oculta degradación. consulta.py no LogQL, compara tenant+outcome SQL parametrizado real. Query correcta no authenticación/scope. Rango/paginación, evita regex global sin label. Métricas de logs duplicadas por replay; dedup antes de alertas cuando necesario. count_over_time ausente no cero sin prueba de fuente. Verificar query de ejemplo en stack aula, no producción. Interpreta count vs rate por segundo.

## Práctica y evidencia

- [Laboratorio 23: consulta](laboratorios/23-consulta.md) · [Código](codigo/consulta.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R734, R735, R731 en el [catálogo de fuentes](../../docs/referencias.md).
