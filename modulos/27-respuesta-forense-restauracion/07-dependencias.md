# 07. Dependencias, radio de impacto y orden de recuperación

[Índice](README.md) · [Código relacionado](codigo/dependencias.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Los servicios son grafos dirigidos: proxy depende de API, API depende de DB, identidad y storage; monitoreo debe disponer de ruta de aviso independiente; backups y DNS pueden ser raíces compartidas. Si cae DB, proxy puede seguir respondiendo 502 y health de proxy verde. La contención de un componente común afecta todos los dependientes, no sólo tenant investigado. No probar apagones en producción por curiosidad.

En DAG, cada nodo declara prerrequisitos; topological sort encuentra capas con dependencias satisfechas. Si A depende de B y B de A, ciclo exige revisar modelo (podría ser dependencia circular real que se resuelve con modo de arranque degradado). Si dependencia no inventariada, detener. El programa calcula layers y afectados transitive. Ejemplo db→api→proxy: recuperación db, api, proxy; afectar db impacta api y proxy. Si identidad independiente se recupera junto con DB, medir ambos. Un grafo de papel no prueba readiness, disponibilidad, compatibilidad, ni capacidad; antes de pasar capa validar owner y salud de nodo.

Considerar también secreto/certificado, reloj, redes privadas, DNS, licencia, acceso administrativo alternativo y proveedor. Cuidado con restaurar todos los servicios sobre host posiblemente comprometido. Diseñar entorno de recuperación limpio con datos mínimos. El plan de corte final requiere aprobación separada; este módulo sólo propone secuencia y valida fixture. Prueba negativa: ciclo y nodo faltante rechazados.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con dependencias.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R837 — [NIST SP 800-184 (2016)](https://csrc.nist.gov/pubs/sp/800/184/final). Planificación recuperación.
