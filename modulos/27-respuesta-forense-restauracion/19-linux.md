# 19. Forense Linux: fuentes, journal y logs de servicio

[Índice](README.md) · [Código relacionado](codigo/linux_fixture.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Linux ofrece señales de systemd/journal, auth logs según distro, auditd si habilitado, aplicaciones, contenedores y despliegues. Una consulta autorizada sobre exportación de journal de aula puede filtrar unidad y rango, pero la ruta de logs, persistencia, rotación y retención varían. journalctl --file=archivo de VM de aula permite leer fichero exportado compatible; no usar journal personal/productivo para experimentar. No leer /proc de otros procesos ni entornos, credenciales, historial, claves o archivos reservados. El módulo no adquiere estado vivo. Si ambiente real comprometido, personal autorizado determina fiabilidad del host, recolección mínima y herramienta confiable.

El fixture LAB27 unit=demo.service action=reload result=ok ref=chg-01 tiene formato cerrado; regex anclada, enums y longitudes. No es salida real journal, parser no syslog universal. Una operación reload ok demuestra registro de evento del servicio ficticio, no quién originó acción ni si config correcta. Correlacionar ticket, identidad admin, versión de servicio y FIM. Cambios de systemd unidad, permisos y tiempo requieren evidencia de control, no inferir persistencia ni ejecutar búsqueda ofensiva.

Un journal exportado puede incluir datos sensibles y campos de unidad/boot_id; conservar referencia y checksum, analizar sólo copia en VM. Verificar uptime/epoch si fuente reinicia, no comparar sequence entre boots. Si journal no contiene evento, quizá rotó o no se persistió. No borrar ni vacuum logs. Anexo Linux describe consultas de archivos de aula pendientes.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con linux_fixture.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R836 — [NIST SP 800-86 (2006)](https://csrc.nist.gov/pubs/sp/800/86/final). Forense y respuesta; guía histórica conceptual, no recetas actuales.
- R844 — [NIST SP 800-92 (2006)](https://csrc.nist.gov/pubs/sp/800/92/final). Gestión de logs, conceptos.
- R859 — [systemd journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html). Consultas de exportación autorizada; verificar versión.
