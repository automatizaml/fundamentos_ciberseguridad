# 18.22 — BI, People Analytics, consultas agregadas y privacidad

[Índice](README.md) · [Laboratorio V](laboratorios/V-analitica.md) · [Código](codigo/analitica.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio V.

Los reportes parecen menos sensibles que las fichas individuales, pero un agregado puede revelar información si el grupo es pequeño, si se comparan diferencias o si existe conocimiento externo. Por ejemplo, una tabla de costos por empresa y función con una sola persona revela su costo. Un reporte global que aplica filtro de tenant después de agregar puede utilizar datos de varias empresas aunque oculte las filas fuente. El orden lógico de consulta debe preservar autorización antes de agrupar. RLS y roles limitan datos fuente; también se necesita una política de columnas, métricas, filtros y granularidad para cada audiencia.

Un sistema de presupuestos de nómina puede almacenar haberes mensuales de una persona, beneficios, salarios estimados y reglas. Los usuarios de control de gestión necesitan totales por sociedad, centro de costo y período, no necesariamente nombres. Separar vista/proyección autorizada, tabla de hechos y dimensión personal. Las reglas globales de analítica corporativa requieren permiso explícito y segregación de funciones; no usar cuenta del dashboard con acceso de owner. Exportación a Excel o BI crea otra copia cuya seguridad ya no depende de RLS del motor. Proteger almacenamiento, acceso, retención, refresh y entrega de archivos; evitar incluir datos de otra empresa en memoria caché compartida.

Supresión por tamaño mínimo: sólo mostrar grupo con COUNT>=k es una defensa de reducción de riesgo, no un sistema de privacidad diferencial ni anonimización garantizada. Diferencias entre totales, filtros solapados, consultas repetidas, mínimos y máximos pueden deshacer protección. Definir dimensiones y combinaciones permitidas, controlar acceso por finalidad, cuotas y releases estadísticos. No prometer anonimato sólo por borrar nombres. Si el usuario necesita privacidad diferencial, debe definirse sensibilidad, presupuesto de privacidad y mecanismo analizado; queda fuera de esta práctica.

El ejemplo devuelve conteo de documentos por estado y tenant con HAVING COUNT>=umbral. A tiene dos borradores y un firmado; a umbral 2 sólo devuelve borradores. B tiene dos borradores. Aunque ambas respuestas se vean iguales, son calculadas por separado. Si una empresa tiene 3 y otra 2, un dashboard no debería sumar y luego autorizar a la primera. Probar que el predicado de tenant persiste y el umbral es entero positivo. No es un reporte de RRHH real.

En conectores Odoo/BI: distinguir consulta incremental y full refresh, watermark por tenant, consistencia del snapshot, baja o revocación de registros, almacenamiento temporal y credenciales del conector. Si se exporta a otra plataforma, políticas en origen no garantizan destino; aplicar controles allí y documentar transferencias. Las consultas de integración se diseñan como contratos, no como acceso SQL ilimitado al servidor de Odoo.

## Referencias

R300, R304, R313; consultar [fuentes primarias y versiones](../../docs/referencias.md).
