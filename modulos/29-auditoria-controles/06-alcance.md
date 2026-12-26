# 06. Alcance, inventario y matriz de aplicabilidad

[Índice](README.md)

**Objetivo: determinar población y pruebas antes de medir.**

## Desarrollo

Inventario identifica activos y dependencias. Una evaluación de FastAPI sola no incluye DB, cola, filestore, proxy, contenedor, identidad/SMTP y backup por defecto. Documentar cada frontera, dueño, datos, versión, criticidad y estado. Establecer exclusiones con motivo y riesgo residual. No confundir «fuera de alcance» con NA: un activo excluido no fue evaluado; NA significa criterio inaplicable con justificación aprobada. 

El algoritmo matrix cruza criterios con tipos de activos, retorna pares ordenados. Rechaza IDs repetidos para no duplicar población. Caso integrador: tres activos, seis criterios y seis pares aplicables. El total no es 18 porque cada criterio aplica a un tipo. Aplicabilidad real puede depender de entorno, configuración y necesidades, no sólo tipo; el modelo enseña mecanismo. 

Reconciliar inventario esperado y observado mediante identidades estables, no sólo hostname mutable. Si falta db-a o aparece extra, abrir revisión/evidencia, no escanear para descubrir recursos nuevos fuera de autorización. Reducir denominador por exclusión retrospectiva sesga dashboard. 

## Práctica y referencias

Práctica: crear criterio app y dos activos (app/DB), comprobar un par, luego fila duplicada; documentar exclusión separada. Referencias NIST CSF perfiles, M14.

[Fuentes oficiales](referencia/fuentes.md).
