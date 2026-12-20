# Evaluación del módulo 03

[Índice](README.md) · [Soluciones](soluciones.md)

**100 puntos. Tiempo:** 2–3 horas. Trabajo sobre datos ficticios; no ejecutar procedimientos en producción. Entrega explicación, código propio, comandos, versión y salida; distingue evidencia real de resultado esperado. Puedes consultar anexos.

## I. Comprensión (30 puntos; 5 por pregunta)
1. Describe la ruta conceptual de una lectura de archivo desde Python hasta el kernel. ¿Por qué un permiso correcto en el SO no asegura la autorización por persona del portal?
2. Distingue proceso, hilo, PID, PPID y código de salida. ¿Por qué no puedes identificar acción histórica usando solo PID?
3. Para modo 0640, propietario UID 1000, grupo GID 2000, calcula permisos para propietario, miembro del grupo y resto. ¿Qué agrega una ACL y por qué importa el directorio padre?
4. Un proceso solicita crear un archivo con 0666, umask 0027, sin ACL predeterminada. Calcula modo. Repite con directorio solicitado 0777. ¿Modifica umask archivos existentes?
5. Explica SID, token, DACL y SACL. Distingue DACL vacía de nula en el modelo, y UAC de autorización del archivo.
6. Compara cuenta local, dominio AD DS, grupo y OU; explica por qué autenticación Kerberos y GPO configurada no bastan para comprobar autorización efectiva.

## II. Programación y comprobación (40 puntos; 10 por ejercicio)
7. Usa funciones de 03-A para obtener dos retornos, validar PID/PPID y comprobar timeout. Añade una prueba de entrada fuera del contrato. Explica el límite de la prueba.
8. Construye matriz de acceso en 03-B para modos 600, 640 y 750, con tres identidades. Incluye un caso donde propietario tiene menos permisos que grupo. Confirma metadatos en POSIX si está disponible.
9. Construye DACL ficticia con ACE de grupo que permite leer y escribir, denegación explícita de escritura a Ana al principio. Comprueba lectura, escritura, solicitud conjunta y acceso de identidad externa. Justifica el orden sin proponer cambios en Windows real.
10. Con 03-D agrega tres eventos ficticios válidos y dos rechazados en memoria. Comprueba conteos, errores y líneas rechazadas. Define la tasa de error con denominador y explica por qué no equivale a disponibilidad.

## III. Caso integrado y uso de anexos (30 puntos)
11. (20) SAD recibe aviso: «el portal está lento y el backup reportó un error». Construye una receta de diagnóstico de seis pasos: versión/ámbito, recursos, estado del servicio, eventos, espacio/FS y verificación funcional de respaldo. En cada paso elige un comando de anexo Linux o Windows y explica resultado esperado, límite y acción posterior segura. No hace falta usar el sistema de producción; puedes presentar observaciones marcadas como hipotéticas.
12. (10) Ejecuta 03-E o 03-F, registra evidencia de hash y tamaño. Si tienes acceso a ambas plataformas, compara. Explica por qué modo 600 y cantidad de ACE no son métricas directamente equivalentes. Si no tienes Windows, presenta expectativa documentada con limitación.

**Criterio:** objetivo de 80/100, sin omitir límites de autorización. No es una evaluación acreditada. Proteger resultados no significa ocultar fallos.
