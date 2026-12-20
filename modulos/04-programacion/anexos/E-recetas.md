# Anexo 04-E — Recetas de desarrollo defensivo

[Índice](../README.md)

## 1. Convertir una regla humana en prueba

Escribe ámbito, entrada, salida, condición y caso negativo. Ejemplo: revisar activo con criticidad >=4 y respaldo no verificado. Confirma que 3 no activa, 4 sí; False real y cadena "false" producen resultados diferentes según contrato. No inventes resultados faltantes.

## 2. Procesar un texto de tamaño desconocido

Define límite bytes y registros, codificación, estructura, significado de cada campo, tratamiento de inválidos y conservación de evidencia. Lee solo hasta el límite+1 antes de acumular. Para CSV/JSON usa parser, no búsqueda libre de patrones. Si hay dato sensible en error, conserva ordinal/código en lugar de publicar la fila. Un programa de producción requiere estrategia para archivos grandes autorizados, errores de E/S y recursos concurrentes.

## 3. Diagnosticar «el script funcionaba y hoy no»

Confirma intérprete/versión, directorio actual, versión de código, muestra y estado, luego repite una prueba acotada. Si cambia el entorno, no instales paquetes ni cambies políticas automáticamente. Compara diff, prueba y resultado; si hubo cambio rápido de archivo de mismo tamaño, considera caché de bytecode y ejecución en copia nueva. Verifica que import toma el archivo esperado.

## 4. Reporte parcial

Si 8 entradas tienen 2 inválidas, informa 6 aceptadas, 2 rechazadas, y un estado de calidad. No normalices a cero ni lo marques completo. Define cuándo conservar resultado parcial, cuándo bloquear la importación y qué acción humana procede. No uses un reporte parcial para tomar decisiones irreversibles.

## 5. Integridad de una versión

Crea referencia confiable con nombres exactos (o artefactos firmados según arquitectura); luego compara bytes/huella. Registra igual, distinto, ausente, no verificable. Un cambio esperado debe vincularse a revisión autorizada; no sobrescribas referencia automáticamente cada vez que detectes diferencia. Verificar archivo no equivale a restauración.

## 6. Mensajes entre componentes

Especifica framing y tamaño máximo; valida cabecera, lee hasta completar, maneja EOF y timeout, valida codificación y contenido. El par local es entorno controlado, no valida requisitos de red real. No publiques servicios propios de ejemplo, ni reutilices protocolo didáctico para datos sensibles.

## 7. Automatización y revisión

Define qué significa cada código de retorno. Separa stdout/stderr. El orquestador registra decisión sin ocultar error. Prueba positivos, negativos y límites con versión exacta. Revisa git diff/diff --cached y prepara archivos concretos. Un commit sin pruebas no demuestra cumplimiento; tests sin revisión tampoco eliminan errores por completo.

## Plantilla de contrato

| Campo | Caso sintético |
|---|---|
| Identidad/ámbito | SAD, conjunto de registros de prueba |
| Entrada | JSONL o formato de texto fijo, tamaño máximo indicado |
| Transformación | Parser, filtro y agregación |
| Salida | JSON acotado a métricas |
| Estados | Éxito, alerta, argumento inválido, dato parcial/inválido |
| Prueba positiva | muestra limpia, conteos coinciden |
| Prueba negativa | fecha imposible, rechazo visible |
| Evidencia | versión, comando, estado, salida saneada |
| Límite | no autentica logs ni mide disponibilidad |
