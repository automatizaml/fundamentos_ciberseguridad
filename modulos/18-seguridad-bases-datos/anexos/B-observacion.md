# Anexo B — Consultas y oráculos específicos

[Índice](../README.md)

Ejecutados desde la raíz del módulo (CPython 3.12.16, SQLite 3.55.0). Sólo fixtures, biblioteca estándar y directorio temporal propio de concurrencia. No consultan PostgreSQL, ni conectan red. Los filtros unittest deben ejecutar al menos un método; salidas largas se presentan como extractos, no como salida completa.

## Consultas sobre esquema propio, controles y evidencias

| N.º | Comando | Resultado observado | Finalidad |
|---:|---|---|---|
| 1 | `PYTHONPATH=codigo python3 -B -c 'from modelo import preparar; c=preparar(); print(c.execute('"'"'PRAGMA foreign_keys'"'"').fetchone()); c.close()'` | `(1,)` | FK en conexión |
| 2 | `PYTHONPATH=codigo python3 -B -c 'from modelo import preparar; c=preparar(); print(c.execute('"'"'PRAGMA foreign_key_check'"'"').fetchall()); c.close()'` | `[]` | Integridad referencial |
| 3 | `PYTHONPATH=codigo python3 -B -c 'from modelo import preparar; c=preparar(); print(c.execute('"'"'PRAGMA integrity_check'"'"').fetchone()); c.close()'` | `('ok',)` | Integridad estructural de fixture |
| 4 | `PYTHONPATH=codigo python3 -B -c 'from modelo import preparar; c=preparar(); print(c.execute('"'"'PRAGMA table_info(documento)'"'"').fetchall()); c.close()'` | `[(0, 'tenant', 'TEXT', 1, None, 1), (1, 'id', 'INTEGER', 1, None, 2), (2, 'titulo', 'TEXT', 1, None, 0), (3, 'estado', 'TEXT', 1, None, 0), (4, 'version', 'INTEGER', 1, None, 0)]` | Columnas, nulabilidad y PK |
| 5 | `PYTHONPATH=codigo python3 -B -c 'from modelo import preparar; c=preparar(); print(c.execute('"'"'PRAGMA foreign_key_list(fragmento)'"'"').fetchall()); c.close()'` | `[(0, 0, 'documento', 'tenant', 'tenant', 'NO ACTION', 'NO ACTION', 'NONE'), (0, 1, 'documento', 'documento_id', 'id', 'NO ACTION', 'NO ACTION', 'NONE')]` | Columnas FK y acciones |
| 6 | `PYTHONPATH=codigo python3 -B -c 'from modelo import preparar; c=preparar(); print(c.execute('"'"'PRAGMA index_list(documento)'"'"').fetchall()); c.close()'` | `[(0, 'sqlite_autoindex_documento_1', 1, 'pk', 0)]` | Índice propio de PK |
| 7 | `PYTHONPATH=codigo python3 -B -c 'from modelo import preparar; c=preparar(); print(c.execute('"'"'PRAGMA index_info(sqlite_autoindex_documento_1)'"'"').fetchall()); c.close()'` | `[(0, 0, 'tenant'), (1, 1, 'id')]` | Orden de índice compuesto |
| 8 | `PYTHONPATH=codigo python3 -B -c 'from modelo import preparar; c=preparar(); print(c.execute('"'"'SELECT tenant,count(*) FROM documento GROUP BY tenant ORDER BY tenant'"'"').fetchall()); c.close()'` | `[('A', 3), ('B', 2)]` | Denominador de datos |
| 9 | `PYTHONPATH=codigo python3 -B -c 'from modelo import preparar; c=preparar(); print(c.execute('"'"'SELECT id FROM documento WHERE tenant=? ORDER BY id'"'"',('"'"'A'"'"',)).fetchall()); c.close()'` | `[(1,), (2,), (3,)]` | Ids de A |
| 10 | `PYTHONPATH=codigo python3 -B -c 'from modelo import preparar; c=preparar(); print(c.execute('"'"'SELECT id FROM documento WHERE tenant=? ORDER BY id'"'"',('"'"'B'"'"',)).fetchall()); c.close()'` | `[(1,), (4,)]` | Ids de B |
| 11 | `PYTHONPATH=codigo python3 -B -c 'from modelo import preparar; c=preparar(); print(c.execute('"'"'SELECT count(*) FROM documento WHERE tenant=? AND id=?'"'"',('"'"'A'"'"',4)).fetchone()); c.close()'` | `(0,)` | Recurso ausente en A |
| 12 | `PYTHONPATH=codigo python3 -B -c 'from modelo import preparar; c=preparar(); print(c.execute('"'"'SELECT tenant,count(*) FROM fragmento GROUP BY tenant ORDER BY tenant'"'"').fetchall()); c.close()'` | `[('A', 2), ('B', 2)]` | Fragmentos por ámbito |
| 13 | `PYTHONPATH=codigo python3 -B -c 'from motor import observar; print(observar('"'"'A'"'"',1)['"'"'plan'"'"'])'` | `['SEARCH documento USING INDEX sqlite_autoindex_documento_1 (tenant=? AND id=?)']` | Plan SQLite con índice |
| 14 | `PYTHONPATH=codigo python3 -B -c 'from motor import observar; print(observar('"'"'A'"'"',1)['"'"'plan'"'"']==observar('"'"'B'"'"',1)['"'"'plan'"'"'])'` | `True` | Misma estructura |
| 15 | `PYTHONPATH=codigo python3 -B -c 'from parametros import ejemplo; print(ejemplo()['"'"'apostrofe'"'"'])'` | `[(1, "O'Reilly y Cía")]` | Nombre apostrofado |
| 16 | `PYTHONPATH=codigo python3 -B -c 'from parametros import ejemplo; print(ejemplo()['"'"'otro'"'"'])'` | `[]` | Ámbito separado |
| 17 | `PYTHONPATH=codigo python3 -B -c 'from dinamica import construir; print(construir('"'"'B'"'"','"'"'titulo'"'"','"'"'asc'"'"',1))'` | `('SELECT id,titulo,version FROM documento WHERE tenant=? ORDER BY titulo ASC,id ASC LIMIT ?', ('B', 1))` | Estructura/valores |
| 18 | `PYTHONPATH=codigo python3 -B -c 'from dinamica import construir; print(construir('"'"'A'"'"','"'"'version'"'"','"'"'desc'"'"',20))'` | `('SELECT id,titulo,version FROM documento WHERE tenant=? ORDER BY version DESC,id ASC LIMIT ?', ('A', 20))` | Otra combinación autorizada |
| 19 | `PYTHONPATH=codigo python3 -B -c 'from busqueda import patron; print(patron('"'"'100%'"'"'))'` | `%100!%%` | LIKE literal porcentaje |
| 20 | `PYTHONPATH=codigo python3 -B -c 'from busqueda import patron; print(patron('"'"'Plan_2026'"'"'))'` | `%Plan!_2026%` | LIKE literal guion bajo |
| 21 | `PYTHONPATH=codigo python3 -B -c 'from busqueda import patron; print(patron('"'"'!'"'"'))'` | `%!!%` | Carácter de escape |
| 22 | `PYTHONPATH=codigo python3 -B -c 'from identidad import resolver,autorizado; print(autorizado(resolver('"'"'leo'"'"','"'"'A'"'"'),'"'"'leer'"'"','"'"'A'"'"'))'` | `True` | Lector puede leer |
| 23 | `PYTHONPATH=codigo python3 -B -c 'from identidad import resolver,autorizado; print(autorizado(resolver('"'"'leo'"'"','"'"'A'"'"'),'"'"'firmar'"'"','"'"'A'"'"'))'` | `False` | Lector no firma |
| 24 | `PYTHONPATH=codigo python3 -B -c 'from roles import permite; print(permite('"'"'api'"'"','"'"'truncate'"'"'))'` | `False` | ACL modelo |
| 25 | `PYTHONPATH=codigo python3 -B -c 'from roles import revisar; print(revisar('"'"'api'"'"',(False,False,False)))'` | `True` | Atributos modelo |
| 26 | `PYTHONPATH=codigo python3 -B -c 'from rls import Fila,politica; print(politica(None,Fila('"'"'A'"'"','"'"'borrador'"'"'),(True,)))'` | `False` | Sin contexto |
| 27 | `PYTHONPATH=codigo python3 -B -c 'from rls import Fila,cambio; print(cambio('"'"'A'"'"',Fila('"'"'A'"'"','"'"'borrador'"'"'),Fila('"'"'B'"'"','"'"'borrador'"'"')))'` | `False` | Cambio de tenant denegado |
| 28 | `PYTHONPATH=codigo python3 -B -c 'from pool import ejemplo; print(ejemplo()['"'"'entre'"'"'])'` | `None` | Limpieza de modelo |
| 29 | `PYTHONPATH=codigo python3 -B -c 'from restricciones import ejemplo; print(ejemplo()['"'"'referencia_cruzada'"'"'])'` | `DENEGADO` | FK negativa |
| 30 | `PYTHONPATH=codigo python3 -B -c 'from restricciones import ejemplo; print(ejemplo()['"'"'valido'"'"'])'` | `PASA` | FK positiva |
| 31 | `PYTHONPATH=codigo python3 -B -c 'from transacciones import ejemplo; print(ejemplo()['"'"'rollback'"'"'])'` | `('borrador', 1)` | Estado tras rollback |
| 32 | `PYTHONPATH=codigo python3 -B -c 'from transacciones import ejemplo; print(ejemplo()['"'"'eventos'"'"'])'` | `1` | Evento confirmado |
| 33 | `PYTHONPATH=codigo python3 -B -c 'from transacciones import ejemplo; print(ejemplo()['"'"'B'"'"'])'` | `('borrador', 1)` | B intacta |
| 34 | `PYTHONPATH=codigo python3 -B -c 'from concurrencia import ejecutar; print(ejecutar()['"'"'actualizaciones'"'"'])'` | `[1, 0]` | Compare-and-swap |
| 35 | `PYTHONPATH=codigo python3 -B -c 'from concurrencia import ejecutar; print(ejecutar()['"'"'final'"'"'])'` | `2` | Versión final |
| 36 | `PYTHONPATH=codigo python3 -B -c 'from vistas import ejemplo; print(ejemplo()['"'"'columnas'"'"'])'` | `['id', 'estado']` | Proyección |
| 37 | `PYTHONPATH=codigo python3 -B -c 'from orm import ejemplo; print(ejemplo()['"'"'A4'"'"'])'` | `None` | No entrega recurso ajeno |
| 38 | `PYTHONPATH=codigo python3 -B -c 'from conexion import revisar,BASE; print(revisar({**BASE,'"'"'tls'"'"':'"'"'require'"'"'}))'` | `['tls']` | Contrato TLS declarado |
| 39 | `PYTHONPATH=codigo python3 -B -c 'from conexion import revisar,BASE; print(revisar({**BASE,'"'"'timeout_ms'"'"':0}))'` | `['timeout_ms']` | Timeout inválido |
| 40 | `PYTHONPATH=codigo python3 -B -c 'from funciones import ejemplo; print(ejemplo()['"'"'abierto'"'"'])'` | `['search_path', 'public']` | Privilegios y search_path |
| 41 | `PYTHONPATH=codigo python3 -B -c 'import json; from auditoria import ejemplo; print(sorted(json.loads(ejemplo())))'` | `['actor', 'correlacion', 'operacion', 'resultado', 'tenant']` | Claves de evento |
| 42 | `PYTHONPATH=codigo python3 -B -c 'from presupuesto import admitir; print(admitir(100,50,31,5))'` | `True` | Límite admitido |
| 43 | `PYTHONPATH=codigo python3 -B -c 'from presupuesto import admitir; print(admitir(100,50,31,6))'` | `False` | Exceso concurrencia |
| 44 | `PYTHONPATH=codigo python3 -B -c 'from respaldo import ejemplo; print(ejemplo()['"'"'copia_independiente'"'"'])'` | `True` | Restore independiente |
| 45 | `PYTHONPATH=codigo python3 -B -c 'from migracion import ejemplo; print(ejemplo()['"'"'rollback'"'"'])'` | `True` | Rollback DDL SQLite |
| 46 | `PYTHONPATH=codigo python3 -B -c 'from rag import ejemplo; print(ejemplo()['"'"'A'"'"'])'` | `[(1, 1, 1), (2, 1, 1)]` | Ranking de A |
| 47 | `PYTHONPATH=codigo python3 -B -c 'from rag import ejemplo; print(ejemplo()['"'"'B'"'"'])'` | `[(1, 1, 2)]` | Ranking de B |
| 48 | `PYTHONPATH=codigo python3 -B -c 'from analitica import ejemplo; print(ejemplo()['"'"'A'"'"'])'` | `[('borrador', 2)]` | Supresión por umbral |
| 49 | `PYTHONPATH=codigo python3 -B -c 'from errores import traducir; print(traducir('"'"'40P01'"'"'))'` | `(503, 'REINTENTO_TRANSACCION')` | Categoría de reintento |
| 50 | `PYTHONPATH=codigo python3 -B -c 'from errores import traducir; print(traducir('"'"'42501'"'"'))'` | `(403, 'DENEGADO')` | Categoría de autorización |
| 51 | `PYTHONPATH=codigo python3 -B -c 'from integrador import ejecutar; print(ejecutar()['"'"'gate'"'"'])'` | `PENDIENTE` | Compuerta pendiente |
| 52 | `PYTHONPATH=codigo python3 -B -c 'from integrador import ejecutar; print(ejecutar()['"'"'locales_pasan'"'"'])'` | `10` | Conteo de locales |
| 53 | `PYTHONPATH=codigo python3 -B -c 'from integrador import ejecutar; print(sorted(k for k,v in ejecutar()['"'"'controles'"'"'].items() if v=='"'"'NO_EJECUTADO'"'"'))'` | `['pitr', 'pool_real', 'rls_postgresql', 'roles_postgresql', 'tls_hba']` | Pendientes sin disfraz |

**Total: 53 comandos distintos ejecutados con salida 0.** Varias entradas observan el mismo mecanismo; no equivalen a controles independientes.
