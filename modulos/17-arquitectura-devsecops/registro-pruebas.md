# Registro técnico de verificación

[Índice](README.md)

Fecha editorial: 20-12-2026. Entorno de verificación CPython 3.12.16; biblioteca estándar. Se ejecutaron individualmente los 21 programas y la suite de 175 métodos, todos aprobados sin saltos. Dentro de un método se recorren las nueve combinaciones de escala de riesgo; no se suman como métodos adicionales. Seis pruebas de instantáneas concilian fixtures con código; no son seis plataformas reales.

- 21 lecciones, 21 laboratorios guiados, 21 programas originales; 252 expresiones evaluadas (85+79+88). 102 comandos distintos en D ejecutados satisfactoriamente. 30 referencias de plataforma en E no ejecutadas. 37 recetas F y ocho plantillas.
- El servidor HTTP propio usa loopback, puerto efímero, tres GET fijas, límites temporales y cierre. Estados 200, 200, 404; DTO, longitud, Content-Type, Cache-Control, CSP y nosniff comprobados. Sin TLS, HSTS, navegador ni prueba real CORS. No hay HTTP externo.
- El ZIP real en memoria tiene cuatro miembros fijos (README.txt, app.py, deps.json y sbom.json); contiene código mínimo de aula, metadatos sintéticos de dependencias, no la aplicación documental ni el servidor HTTP de K. 1049 bytes, SHA-256 0fd44e625e3b6773eaef11ac1ee5c0fee8c416af7122cea5355a6bdbe6c01163; SHA-256 del manifiesto canónico 47670507d10af95314f3de043d1c9c65ca7afe408baac1da7230deb674d81bb1. Repetición local y cotejo de miembros, tamaños y hashes; no se extrae ni ejecuta ZIP.
- El DFD es un modelo con 11 componentes, 10 aristas, nueve cruces; diez hipótesis de amenazas. No evalúa una arquitectura real. Controles de diseño y revisiones AST, dependencias, SBOM, baseline y CI son limitados a código o datos de aula. No hay CI alojada, contenedores efectivos, autenticación real, bases externas, prueba de infraestructura o paquetes instalados para auditoría.
- Integrador: 5/10 requisitos PASA, 3 NO_EJECUTADO, 2 BLOQUEADO. 8/10 checks PASA; trazabilidad PENDIENTE y procedencia BLOQUEADO. Resultado PENDIENTE. Otra identidad de candidato devuelve ARTEFACTO_DISTINTO. Verificación local de declaración de procedencia no autentica al constructor ni alcanza ningún nivel SLSA acreditado.
- Los oráculos de canary usan contadores sintéticos, no métricas de tráfico o recuperación real. Ningún despliegue realizado.
- Se corrigió además una discrepancia de metadatos de módulo 13 en los tres índices globales (129 métodos según su registro, no 130); no se alteraron sus pruebas ni se modificó su contenido de enseñanza.

Para repetir: ejecutar python3 -B -m unittest discover -s tests -q desde el módulo y contrastar Anexo D. Un tiempo de ejecución no es benchmark. Resultados condicionados a los fixtures, versión, contrato y alcance documentados.
