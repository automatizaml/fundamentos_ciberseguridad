# 42 · Competencia, seguridad de personas, cultura y gestión del cambio

**Competencia:** traducir necesidades de seguridad a conductas observables y controlar cambios que afectan riesgos.

La formación no es solo un curso anual; depende de tareas. Un técnico que restaura DB necesita práctica de restauración, no solo reconocer phishing. Un responsable de RRHH necesita entender ciclo de acceso, clasificación, transferencias y reportar incidentes; un soporte no debe acceder por defecto a todos los documentos de clientes. La competencia se demuestra con tareas, evaluación, experiencia o supervisión apropiadas. Registrar asistencia no demuestra capacidad. La sensibilización ayuda a comprender las consecuencias y cuándo escalar.

## Matriz de competencias

| Rol | Competencia | Evidencia posible | Revisión |
|---|---|---|---|
| soporte de firma | resolver sin acceder indebidamente | escenarios sintéticos y prueba de autorización | cambios de flujo |
| operador DB | restore consistente | ensayo y resultados | versiones/cambios |
| dueño riesgos | estimar y decidir dentro de autoridad | caso evaluado y revisión | cambio de método |
| RRHH | jornada de alta/baja y protección de datos | simulación de salida | cambio de proceso |
| crisis | activar continuidad y comunicar | tabletop | nuevo BCP |

La cultura afecta el reporte: si se castiga toda señal, se ocultan errores y frecuencia observada cae artificialmente. Una métrica de incidentes a la baja puede reflejar detección peor, no mejora. Distingue errores de buena fe y conductas indebidas según procesos autorizados. No publicar datos de personas ni utilizar casos reales como material de entrenamiento sin autorización y base apropiada.

## Gestión de cambios

Cambio de un IdP, versión de Odoo, migración de PostgreSQL, ajuste de workflow de firma o modelo IA puede afectar riesgos. Antes del cambio: objetivo, alcance, datos, dependencias, pruebas, riesgo actual/objetivo, reversión, responsables y aprobación. Después: verifica resultado, logs minimizados, condiciones de rollback, actualizar inventario, controles, SoA y planes si aplica. Cambios urgentes requieren tratamiento explícito, no excepción indefinida.

Un control de acceso puede aprobar hoy y fallar tras agregar endpoint de exportación. Automatizar pruebas ayuda, pero cobertura debe ampliarse. Un cambio de proveedor correo puede afectar ubicación de datos y RTO; consulta contrato, no supongas requisitos legales. El SGSI convierte análisis de cambios en actividad recurrente.

**Práctica:** modela migración de tenant de prueba: qué pruebas seguirían siendo válidas y cuáles deben repetirse; qué BIA/SoA cambia; cómo se forma suplente. Completa [cambios](plantillas/18-cambios.csv).
