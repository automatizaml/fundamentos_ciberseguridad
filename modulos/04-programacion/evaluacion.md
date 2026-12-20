# Evaluación y caso integrador

[Índice](README.md) · [Soluciones](soluciones.md)

**100 puntos. Dedicación:** 2–3 horas. Utiliza solo muestras sintéticas; no administres servicios o archivos ajenos. Entrega razonamiento, código propio, versión, comandos, salida y limitaciones. Diferencia resultado observado del previsto.

## Parte I — Conceptos (30 puntos; 5 por pregunta)

1. Diferencia "false", False, None y 0. ¿Por qué bool("false") y isinstance(True,int) son riesgos de interpretación si el código espera valores explícitos?
2. Explica el contrato de una función de validación, la diferencia entre excepción y retorno normal, y el papel de with. ¿Por qué capturar todo error y devolver éxito degrada evidencia?
3. Para el patrón AS-[0-9]{3}, compara fullmatch y search frente a "AS-001x". Explica sintaxis versus semántica con una fecha de febrero inválida.
4. Explica por qué split(",") no sustituye parser CSV y por qué JSON sintácticamente correcto no asegura el esquema. Distingue rechazo de fila y archivo no interpretable.
5. Describe qué comprueba SHA-256 con referencia confiable. Explica igual, distinto, ausente, no verificable y por qué el hash no demuestra autenticidad o recuperación funcional.
6. Diseña el encuadre de "día" en el protocolo local (longitud 2 bytes big endian y carga UTF-8). ¿Por qué recv no garantiza número solicitado y qué significa EOF antes de completar?

## Parte II — Programación (40 puntos; 10 por pregunta)

7. Crea 4 activos válidos ficticios. Usa evaluar, comprueba resultado y agrega un caso con ID duplicado. Prueba criticidad False y explica rechazo.
8. Construye texto de cuatro eventos: dos OK (servicios distintos), un ERROR y una fecha inválida. Con resumen comprueba conteos, errores y rechazos. Agrega prueba para sufijo no válido.
9. En una carpeta TemporaryDirectory, crea los dos archivos elegidos del manifiesto. Cambia uno y elimina otro. Añade resultado de no_verificable por exceso de tamaño en una ejecución independiente. Explica por qué no se comparan todos los archivos del directorio.
10. Ejecuta la CLI para tres estados válidos de retorno y un argumento inválido. Registra stdout y stderr en archivos propios o sesión de prueba y muestra código. Ejecuta suite y describe regresión del parser en copia local.

## Parte III — Caso integrador (30 puntos)

11. (20) SAD quiere revisar un inventario y los eventos de respaldo, sin conectar a servicios reales. Diseña un flujo de automatización defensiva que reutilice funciones del módulo: contrato, datos ficticios, lectura/validación, reporte por servicio, calidad de datos, criterio de alerta y acción humana. Incluye tres pruebas positivas/negativas y describe cómo confirmar versión del código. No mezcles errores de formato con fallos de servicio ni asumas que el backup puede restaurarse. Una salida parcial no puede declararse informe de éxito.
12. (10) Ejecuta el laboratorio Git local o describe con comandos verificables cómo harías el cambio en una copia temporal. Distingue árbol de trabajo, índice, commit, rama. Registra diff y resultado de pruebas. Explica por qué .gitignore y un hash de commit no garantizan confidencialidad ni autoría.

Meta pedagógica propuesta: 80/100 sin omitir límites de alcance. No representa acreditación.
