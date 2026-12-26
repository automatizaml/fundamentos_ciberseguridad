# A. Catálogo de demostraciones y clases de prueba ejecutadas

Desde la raíz del módulo: Python 3.12.16, biblioteca estándar, entorno aislado. Entradas sintéticas, sin red. Salidas de demo en [JSON](../fixtures/demos-observadas.json). Cada fila son dos invocaciones ejecutadas, no instrucciones sobre un host real.

| # | Demostración | Clase de prueba | Casos |
|---:|---|---|---:|
| 1 | `python3 -B codigo/demo.py triage` | `python3 -B -m unittest discover -s tests -k Triage` | 4 |
| 2 | `python3 -B codigo/demo.py casos` | `python3 -B -m unittest discover -s tests -k Casos` | 5 |
| 3 | `python3 -B codigo/demo.py utc` | `python3 -B -m unittest discover -s tests -k Utc` | 5 |
| 4 | `python3 -B codigo/demo.py plazos` | `python3 -B -m unittest discover -s tests -k Plazos` | 4 |
| 5 | `python3 -B codigo/demo.py aprobacion` | `python3 -B -m unittest discover -s tests -k Aprobacion` | 5 |
| 6 | `python3 -B codigo/demo.py dependencias` | `python3 -B -m unittest discover -s tests -k Dependencias` | 4 |
| 7 | `python3 -B codigo/demo.py huella` | `python3 -B -m unittest discover -s tests -k Huella` | 5 |
| 8 | `python3 -B codigo/demo.py adquisicion` | `python3 -B -m unittest discover -s tests -k Adquisicion` | 5 |
| 9 | `python3 -B codigo/demo.py custodia` | `python3 -B -m unittest discover -s tests -k Custodia` | 5 |
| 10 | `python3 -B codigo/demo.py imagen` | `python3 -B -m unittest discover -s tests -k Imagen` | 4 |
| 11 | `python3 -B codigo/demo.py metadata` | `python3 -B -m unittest discover -s tests -k Metadata` | 3 |
| 12 | `python3 -B codigo/demo.py eventos` | `python3 -B -m unittest discover -s tests -k Eventos` | 5 |
| 13 | `python3 -B codigo/demo.py timeline` | `python3 -B -m unittest discover -s tests -k Timeline` | 4 |
| 14 | `python3 -B codigo/demo.py correlacion` | `python3 -B -m unittest discover -s tests -k Correlacion` | 4 |
| 15 | `python3 -B codigo/demo.py linux_fixture` | `python3 -B -m unittest discover -s tests -k Linux` | 3 |
| 16 | `python3 -B codigo/demo.py windows_fixture` | `python3 -B -m unittest discover -s tests -k Windows` | 3 |
| 17 | `python3 -B codigo/demo.py cloud_fixture` | `python3 -B -m unittest discover -s tests -k Cloud` | 4 |
| 18 | `python3 -B codigo/demo.py privacidad` | `python3 -B -m unittest discover -s tests -k Privacidad` | 3 |
| 19 | `python3 -B codigo/demo.py hipotesis` | `python3 -B -m unittest discover -s tests -k Hipotesis` | 4 |
| 20 | `python3 -B codigo/demo.py rpo` | `python3 -B -m unittest discover -s tests -k Rpo` | 3 |
| 21 | `python3 -B codigo/demo.py cadena_backup` | `python3 -B -m unittest discover -s tests -k Cadena` | 4 |
| 22 | `python3 -B codigo/demo.py backup_sqlite` | `python3 -B -m unittest discover -s tests -k Backup` | 4 |
| 23 | `python3 -B codigo/demo.py replay` | `python3 -B -m unittest discover -s tests -k Replay` | 5 |
| 24 | `python3 -B codigo/demo.py restore_files` | `python3 -B -m unittest discover -s tests -k RestoreFiles` | 4 |
| 25 | `python3 -B codigo/demo.py tenant_restore` | `python3 -B -m unittest discover -s tests -k TenantRestore` | 4 |
| 26 | `python3 -B codigo/demo.py servicio` | `python3 -B -m unittest discover -s tests -k Servicio` | 3 |
| 27 | `python3 -B codigo/demo.py metricas` | `python3 -B -m unittest discover -s tests -k Metricas` | 4 |
| 28 | `python3 -B codigo/demo.py comunicacion` | `python3 -B -m unittest discover -s tests -k Comunicacion` | 3 |
| 29 | `python3 -B codigo/demo.py acciones` | `python3 -B -m unittest discover -s tests -k Acciones` | 4 |
| 30 | `python3 -B codigo/demo.py causa` | `python3 -B -m unittest discover -s tests -k Causa` | 3 |
| 31 | `python3 -B codigo/demo.py integrador` | `python3 -B -m unittest discover -s tests -k Integrador` | 5 |
| 32 | `python3 -B codigo/demo.py restore_disk` | `python3 -B -m unittest discover -s tests -k RestoreDisk` | 4 |
| 33 | `python3 -B codigo/demo.py reconciliacion` | `python3 -B -m unittest discover -s tests -k Reconciliacion` | 4 |

Las clases se ejecutaron de forma independiente y se comprobó exactamente su número de pruebas. Suite completa y gate en B.
