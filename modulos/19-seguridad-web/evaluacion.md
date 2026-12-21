# Evaluación — Módulo 19

[Índice](README.md) · [Soluciones razonadas](soluciones.md)

**100 puntos.** 60 de razonamiento y 40 de práctica. El objetivo es demostrar el mecanismo y sus límites, no memorizar nombres de vulnerabilidades. Trabajar exclusivamente con fixtures. No instalar un portal de prueba accesible desde red ni ejecutar ataques o peticiones a otros servicios.

## Parte I — Razonamiento (60 puntos)

Cada pregunta vale 6: tres por mecanismo correcto, dos por invariante y verificación, uno por limitación o hipótesis.

1. Un portal en `https://portal.lab.test` y su API en `https://api.lab.test` comparten un dominio de sitio. ¿Comparten origen? ¿Qué controles aplican a lectura y escritura? Identifica tres fronteras.
2. El título de un documento puede contener signos de puntuación y comillas. Explica por qué codificar para texto HTML no equivale a codificar para JavaScript, URL o atributo. Diseña un renderer y su oráculo.
3. Un middleware genera CSP; dos usuarios reciben una respuesta cacheada. Explica cómo afectan el nonce, el modo de renderizado y una política report-only. ¿Qué medirías en navegador?
4. Un usuario autenticado puede cambiar títulos por POST. Descompón autenticación, CSRF, CORS y autorización por objeto. ¿Qué deben garantizar las pruebas negativas?
5. Una integración recupera documentos de un servicio autorizado. Explica por qué validar la cadena URL o resolver una vez no prueba la conexión segura. Diseña autoridad, resolución, conexión, redirect y límites.
6. Se recibe un documento en multipart, y el motor de análisis queda indisponible. Describe todas las transiciones de estado, controles de identidad byte a byte y el criterio de liberación.
7. A y B pertenecen a tenants distintos. A solicita el objeto B, cambiando también el tenant en el formulario. Diseña la consulta y la proyección de respuesta. Explica uso de DTO, ACL, y RLS como defensa complementaria, sin asumirla ya ejecutada.
8. Un enlace de descarga caduca a los cinco minutos. Distingue identidad del usuario y autoridad de capacidad, revocación, replay y caché; identifica qué requiere transacción y qué no prueba HMAC.
9. Una vista previa de documentos RAG requiere mostrar resultados y aceptar acciones. Diseña separación de origen, parser, postMessage, cuotas y permiso de herramienta; evita que el contenido no confiable decida la autoridad.
10. El integrador informa 14 controles locales aprobados de 20. ¿Por qué no debe desplegarse como portal productivo? Diseña evidencia requerida para cerrar los seis pendientes.

## Parte II — Práctica (40 puntos)

Cada actividad vale 8: dos por ejecución reproducible, tres por resultado positivo/negativo, dos por explicación de frontera y uno por limitación.

11. Ejecuta L02, L03 y L06. Contrasta el parser HTML local, Node y nonce; completa plantilla 01. No afirmes que existe una prueba browser.
12. Ejecuta L08–L10 y compara matrices. Añade una prueba sobre un caso ficticio adicional donde se deniega modificación. Mantén método, origen y sesión separados.
13. Ejecuta L11–L16. Contrasta el modelo de egreso sin conexión, lectura acotada, hash, temporal privado y ZIP inspeccionado. Define cuándo un archivo puede avanzar a DISPONIBLE y completa plantilla 06.
14. Ejecuta L17–L21 y L27. Identifica todos los resultados ASGI y compara los documentos iniciales/finales con la instantánea. Añade una prueba de objeto/propiedad en memoria para otro caso ficticio sin ampliar el transporte.
15. Ejecuta L28, registra la suite Python y Node y prepara un expediente con plantillas 11–12. Especifica tres pruebas de staging de navegador, una de egreso y una de almacenamiento; marca NO_EJECUTADO si no hay infraestructura.

## Rúbrica

- 90–100: distingue mecanismo, garantía y evidencia; aplica controles a composición de fronteras y reproduce pruebas.
- 75–89: logra los mecanismos principales, con brechas secundarias de evidencia.
- 60–74: comprende conceptos, necesita refuerzo de casos negativos o límites.
- Menos de 60: repasar lecciones 01–18 y laboratorios guiados.

Una afirmación de seguridad productiva sin prueba suficiente no suma los puntos de evidencia. Una corrección que permite acceso entre tenants, promoción sin dictamen, o pérdida de integridad invalida ese caso independientemente del HTTP status.
