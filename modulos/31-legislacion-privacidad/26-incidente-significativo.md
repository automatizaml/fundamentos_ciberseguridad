# 26 · ¿Cuándo es significativo un incidente?

La significancia regulatoria no es CVSS ni una puntuación de SIEM. Art. 27 Ley 21.663 considera capacidad de interrumpir continuidad de servicio esencial, afectar integridad física o salud, o afectar sistemas informáticos con datos personales, considerando entre otros número de personas, duración y alcance geográfico. Verificar criterios y reglamentación aplicables. El reporte art. 9 se refiere a incidentes que puedan tener efectos significativos, no solo daño consumado.

Caso: un servicio esencial no puede emitir documentos durante una falla. El volumen de usuarios, criticidad y alternativas importan; una caída breve puede generar efecto material si ocurre en una ventana crítica. Otro caso: una credencial expuesta permite potencial acceso a documentos personales, aunque aún no se haya probado descarga. Investigar y escalar sin esperar prueba absoluta.

Usar tres estados (sí, no, desconocido) por condición y decisión de revisión humana. Si hay señal positiva, escalar candidato; si incertidumbre material, no declarar no significativo. Registrar fuentes, hora, hechos, limitaciones y quién resuelve. No usar un número inventado de usuarios como umbral legal general.

[L23](laboratorios/L23-significancia.md) enseña esa lógica; se usa solo con hechos ficticios. Fuente [R930](referencia/fuentes.md#r930), art. 27.
