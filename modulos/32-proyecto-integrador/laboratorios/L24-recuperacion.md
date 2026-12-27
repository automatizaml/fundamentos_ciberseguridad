# L24-recuperacion · Snapshot SQLite, ledger y cuarentena

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../34-restore-cuarentena.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k restore_quarantine -v
python3 -m unittest discover -s tests -k backup_tamper -v
python3 -m unittest discover -s tests -k ledger_tamper -v
python3 -m unittest discover -s tests -k restore_never_overwrite -v
~~~

## Interpretar resultados

**Oráculo:** RESTORE_PENDING; suprimido no reaparece; sesiones revocadas; 503; tag/ledger inválido rechazado; no sobrescribe.

Backup API real, AES-GCM, relectura y file creation exclusiva; no PITR PostgreSQL.

## Extensión de práctica
Diseña ledger antiguo firmado: por qué frescura independiente es requisito.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
