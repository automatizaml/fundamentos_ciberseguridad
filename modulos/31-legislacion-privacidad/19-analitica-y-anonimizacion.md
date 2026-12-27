# 19 · Seudonimización, agregación y anonimización

Una tabla sin nombre puede seguir siendo identificable: cargo único, comuna pequeña, antigüedad y fecha de nacimiento permiten vinculación. Seudonimización conserva posibilidad de atribución mediante información adicional; sigue requiriendo controles. Anonimización exige analizar posibilidad razonable de reidentificación, incluidos datos auxiliares y publicaciones sucesivas.

Caso People Analytics: nómina con atributos, salario y antigüedad. En vez de entregar detalle, calcular medias por área y bandas de antigüedad. Si un grupo de una persona tiene media igual a su salario, hay revelación directa. Incluso grupos de cinco pueden ser homogéneos o combinables: restar dos informes con particiones solapadas revela un individuo.

| Técnica | Ayuda | No resuelve |
|---|---|---|
| eliminar nombre | identificación directa | cuasi-identificadores |
| token/HMAC | separar identidad operativa | enlace entre filas o ataque con llave |
| suprimir grupos pequeños | divulgación directa | diferencias entre informes |
| generalizar | granularidad | datos auxiliares |
| privacidad diferencial | límites matemáticos bajo supuestos | política de presupuesto, correcta implementación |

[L18](laboratorios/L18-agregacion.md) calcula estadísticas de grupos sintéticos y suprime grupos bajo umbral. El umbral es política didáctica, no exigencia legal ni prueba de anonimato. Antes de exportar a Power BI, revisar dimensión, filtros, drill-through, roles y exportación de detalle. Consultar fuentes complementarias sobre riesgo de reidentificación y revisar si se puede alcanzar el propósito sin datos individuales.
