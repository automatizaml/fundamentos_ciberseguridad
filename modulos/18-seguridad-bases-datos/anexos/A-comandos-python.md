# Anexo A — Python, laboratorios y regresión

[Índice](../README.md)

Ejecutados desde la raíz del módulo (CPython 3.12.16, SQLite 3.55.0). Sólo fixtures, biblioteca estándar y directorio temporal propio de concurrencia. No consultan PostgreSQL, ni conectan red. Los filtros unittest deben ejecutar al menos un método; salidas largas se presentan como extractos, no como salida completa.

## Demostraciones originales

| N.º | Comando | Resultado observado | Finalidad |
|---:|---|---|---|
| 1 | `python3 -B codigo/analitica.py` | `{'A': [('borrador', 2)], 'B': [('borrador', 2)]}` | Programa analitica |
| 2 | `python3 -B codigo/auditoria.py` | `{"actor": "ana", "correlacion": 1, "operacion": "leer", "resultado": "PASA", "tenant": "A"}` | Programa auditoria |
| 3 | `python3 -B codigo/busqueda.py` | `{'porcentaje': [(2, 'Plan 100%')], 'guion': [(3, 'Plan_2026')], 'plan': []}` | Programa busqueda |
| 4 | `python3 -B codigo/concurrencia.py` | `{'lecturas': [1, 1], 'actualizaciones': [1, 0], 'final': 2}` | Programa concurrencia |
| 5 | `python3 -B codigo/conexion.py` | `{'base': [], 'defecto': ['tls', 'pool_max']}` | Programa conexion |
| 6 | `python3 -B codigo/dinamica.py` | `{'consulta': ('SELECT id,titulo,version FROM documento WHERE tenant=? ORDER BY version DESC,id ASC LIMIT ?', ('A', 2)), 'filas': [(3, 'Plan_2026', 2), (1, "O'Reilly y Cía", 1)]}` | Programa dinamica |
| 7 | `python3 -B codigo/errores.py` | `{'40001': (503, 'REINTENTO_TRANSACCION'), '40P01': (503, 'REINTENTO_TRANSACCION'), '23505': (409, 'CONFLICTO'), '42501': (403, 'DENEGADO'), '57014': (503, 'CONSULTA_CANCELADA'), 'OTRO':… (extracto)` | Programa errores |
| 8 | `python3 -B codigo/funciones.py` | `{'base': [], 'abierto': ['search_path', 'public']}` | Programa funciones |
| 9 | `python3 -B codigo/identidad.py` | `{'leer_A': True, 'leer_B': False, 'lector_firma': False}` | Programa identidad |
| 10 | `python3 -B codigo/integrador.py` | `{'controles': {'parametros': 'PASA_LOCAL', 'estructura': 'PASA_LOCAL', 'alcance': 'PASA_LOCAL', 'fk_compuesta': 'PASA_LOCAL', 'firma': 'PASA_LOCAL', 'cas': 'PASA_LOCAL', 'respaldo': 'PA… (extracto)` | Programa integrador |
| 11 | `python3 -B codigo/migracion.py` | `{'rollback': True, 'columna': True, 'filas': 5}` | Programa migracion |
| 12 | `python3 -B codigo/modelo.py` | `{'filas': [('A', 3), ('B', 2)], 'fk': 1}` | Programa modelo |
| 13 | `python3 -B codigo/motor.py` | `{'A': {'plan': ['SEARCH documento USING INDEX sqlite_autoindex_documento_1 (tenant=? AND id=?)'], 'filas': [(1, "O'Reilly y Cía")]}, 'B': {'plan': ['SEARCH documento USING INDEX sqlite_… (extracto)` | Programa motor |
| 14 | `python3 -B codigo/orm.py` | `{'A1': {'id': 1, 'titulo': "O'Reilly y Cía", 'estado': 'borrador'}, 'A4': None, 'B1': {'id': 1, 'titulo': 'Contrato B', 'estado': 'borrador'}}` | Programa orm |
| 15 | `python3 -B codigo/parametros.py` | `{'apostrofe': [(1, "O'Reilly y Cía")], 'otro': []}` | Programa parametros |
| 16 | `python3 -B codigo/pool.py` | `{'primero': 'A', 'entre': None, 'segundo': 'B', 'final': None}` | Programa pool |
| 17 | `python3 -B codigo/presupuesto.py` | `[True, False, False]` | Programa presupuesto |
| 18 | `python3 -B codigo/rag.py` | `{'A': [(1, 1, 1), (2, 1, 1)], 'B': [(1, 1, 2)]}` | Programa rag |
| 19 | `python3 -B codigo/respaldo.py` | `{'restaurado': True, 'origen_cambio': True, 'copia_independiente': True}` | Programa respaldo |
| 20 | `python3 -B codigo/restricciones.py` | `{'valido': 'PASA', 'referencia_cruzada': 'DENEGADO', 'duplicado': 'DENEGADO', 'integridad': []}` | Programa restricciones |
| 21 | `python3 -B codigo/rls.py` | `{'a': True, 'b': False, 'sin_permisiva': False, 'mover': False}` | Programa rls |
| 22 | `python3 -B codigo/roles.py` | `{'api_select': True, 'api_ddl': False, 'runtime_minimo': True}` | Programa roles |
| 23 | `python3 -B codigo/transacciones.py` | `{'rollback': ('borrador', 1), 'firma': 'PASA', 'repetir': 'NO_APLICADO', 'B': ('borrador', 1), 'eventos': 1}` | Programa transacciones |
| 24 | `python3 -B codigo/vistas.py` | `{'columnas': ['id', 'estado'], 'filas': [(1, 'borrador'), (2, 'borrador'), (3, 'firmado')]}` | Programa vistas |

## Casos guiados

| N.º | Comando | Resultado observado | Finalidad |
|---:|---|---|---|
| 25 | `PYTHONPATH=codigo python3 -B -c 'import motor as m; from modelo import preparar; a=m.observar('"'"'A'"'"',1); b=m.observar('"'"'B'"'"',1); assert a['"'"'plan'"'"']==b['"'"'plan'"'"'] and a['"'"'filas'"'"']!=b['"'"'filas'"'"']; assert m.observar('"'"'A'"'"',4)['"'"'filas'"'"']==[]; print('"'"'plan estable; ámbito diferente'"'"')'` | `plan estable; ámbito diferente` | Oráculo adicional A-motor |
| 26 | `PYTHONPATH=codigo python3 -B -c 'import parametros as m; from modelo import preparar; c=preparar(); assert m.buscar(c,'"'"'A'"'"',"O'"'"'Reilly y Cía")==[(1,"O'"'"'Reilly y Cía")]; assert not m.buscar(c,'"'"'B'"'"',"O'"'"'Reilly y Cía"); assert c.execute('"'"'SELECT COUNT(*) FROM documento'"'"').fetchone()==(5,); c.close(); print('"'"'valor literal y cinco filas intactas'"'"')'` | `valor literal y cinco filas intactas` | Oráculo adicional B-parametros |
| 27 | `PYTHONPATH=codigo python3 -B -c 'import dinamica as m; from modelo import preparar; c=preparar(); assert [x[0] for x in m.listar(c,'"'"'A'"'"','"'"'version'"'"','"'"'desc'"'"',2)]==[3,1]; assert m.construir('"'"'B'"'"','"'"'id'"'"','"'"'asc'"'"',1)[1]==('"'"'B'"'"',1); c.close(); print('"'"'fragmentos fijos y parámetros'"'"')'` | `fragmentos fijos y parámetros` | Oráculo adicional C-dinamica |
| 28 | `PYTHONPATH=codigo python3 -B -c 'import busqueda as m; from modelo import preparar; c=preparar(); assert m.buscar(c,'"'"'A'"'"','"'"'%'"'"')==[(2,'"'"'Plan 100%'"'"')]; assert m.buscar(c,'"'"'A'"'"','"'"'_'"'"')==[(3,'"'"'Plan_2026'"'"')]; assert m.patron('"'"'!'"'"')=='"'"'%!!%'"'"'; c.close(); print('"'"'comodines literales'"'"')'` | `comodines literales` | Oráculo adicional D-busqueda |
| 29 | `PYTHONPATH=codigo python3 -B -c 'import modelo as m; from modelo import preparar; c=m.preparar(); assert c.execute('"'"'PRAGMA foreign_keys'"'"').fetchone()==(1,); assert c.execute('"'"'SELECT tenant,count(*) FROM documento GROUP BY tenant ORDER BY tenant'"'"').fetchall()==[('"'"'A'"'"',3),('"'"'B'"'"',2)]; c.close(); print('"'"'esquema y fixture'"'"')'` | `esquema y fixture` | Oráculo adicional E-modelo |
| 30 | `PYTHONPATH=codigo python3 -B -c 'import identidad as m; from modelo import preparar; a=m.resolver('"'"'ana'"'"','"'"'A'"'"'); assert m.autorizado(a,'"'"'firmar'"'"','"'"'A'"'"'); assert not m.autorizado(a,'"'"'firmar'"'"','"'"'B'"'"'); assert not m.autorizado(m.resolver('"'"'leo'"'"','"'"'A'"'"'),'"'"'firmar'"'"','"'"'A'"'"'); print('"'"'autor, otro ámbito, lector'"'"')'` | `autor, otro ámbito, lector` | Oráculo adicional F-identidad |
| 31 | `PYTHONPATH=codigo python3 -B -c 'import roles as m; from modelo import preparar; assert m.permite('"'"'api'"'"','"'"'select'"'"') and not m.permite('"'"'api'"'"','"'"'truncate'"'"'); assert m.revisar('"'"'api'"'"',(False,False,False)); assert not m.revisar('"'"'api'"'"',(False,True,False)); print('"'"'mínimo y atributos'"'"')'` | `mínimo y atributos` | Oráculo adicional G-roles |
| 32 | `PYTHONPATH=codigo python3 -B -c 'import rls as m; from modelo import preparar; a=m.Fila('"'"'A'"'"','"'"'borrador'"'"'); b=m.Fila('"'"'B'"'"','"'"'borrador'"'"'); assert m.politica('"'"'A'"'"',a,(False,True)); assert not m.politica('"'"'A'"'"',a,(True,),False); assert not m.politica('"'"'A'"'"',a,()); assert not m.cambio('"'"'A'"'"',a,b); print('"'"'OR, AND, denegación y cambio'"'"')'` | `OR, AND, denegación y cambio` | Oráculo adicional H-rls |
| 33 | `PYTHONPATH=codigo python3 -B -c 'import pool as m; from modelo import preparar; p=m.Pool(); assert p.contexto is None; exec("try:\n with p.transaccion('"'"'ana'"'"','"'"'A'"'"'):\n  assert p.contexto=='"'"'A'"'"'\n  raise RuntimeError('"'"'aula'"'"')\nexcept RuntimeError: pass"); assert p.contexto is None and not p.activo; print('"'"'limpieza tras fallo'"'"')'` | `limpieza tras fallo` | Oráculo adicional I-pool |
| 34 | `PYTHONPATH=codigo python3 -B -c 'import restricciones as m; from modelo import preparar; c=preparar(); assert m.agregar(c,'"'"'A'"'"',1,2)=='"'"'PASA'"'"'; assert m.agregar(c,'"'"'A'"'"',4,1)=='"'"'DENEGADO'"'"'; assert not c.execute('"'"'PRAGMA foreign_key_check'"'"').fetchall(); c.close(); print('"'"'FK compuesta e integridad'"'"')'` | `FK compuesta e integridad` | Oráculo adicional J-restricciones |
| 35 | `PYTHONPATH=codigo python3 -B -c 'import transacciones as m; from modelo import preparar; from identidad import resolver; c=preparar(); a=resolver('"'"'ana'"'"','"'"'A'"'"'); exec("try:\n m.firmar(c,a,1,1,True)\nexcept RuntimeError: pass"); assert m.estado(c,'"'"'A'"'"',1)==('"'"'borrador'"'"',1); assert m.firmar(c,a,1,1)=='"'"'PASA'"'"'; assert m.firmar(c,a,1,1)=='"'"'NO_APLICADO'"'"'; assert m.estado(c,'"'"'B'"'"',1)==('"'"'borrador'"'"',1); assert c.execute('"'"'SELECT count(*) FROM evento'"'"').fetchone()==(1,); c.close(); print('"'"'rollback, firma y no duplicación'"'"')'` | `rollback, firma y no duplicación` | Oráculo adicional K-transacciones |
| 36 | `PYTHONPATH=codigo python3 -B -c 'import concurrencia as m; from modelo import preparar; r=m.ejecutar(); assert r=={'"'"'lecturas'"'"':[1,1],'"'"'actualizaciones'"'"':[1,0],'"'"'final'"'"':2}; print('"'"'CAS entre dos conexiones'"'"')'` | `CAS entre dos conexiones` | Oráculo adicional L-concurrencia |
| 37 | `PYTHONPATH=codigo python3 -B -c 'import vistas as m; from modelo import preparar; r=m.ejemplo(); assert r['"'"'columnas'"'"']==['"'"'id'"'"','"'"'estado'"'"']; assert len(r['"'"'filas'"'"'])==3; print('"'"'proyección cerrada'"'"')'` | `proyección cerrada` | Oráculo adicional M-vistas |
| 38 | `PYTHONPATH=codigo python3 -B -c 'import orm as m; from modelo import preparar; from identidad import resolver; c=preparar(); r=m.Repositorio(c); assert r.obtener(resolver('"'"'ana'"'"','"'"'A'"'"'),4) is None; assert r.obtener(resolver('"'"'bea'"'"','"'"'B'"'"'),4)['"'"'id'"'"']==4; assert set(r.obtener(resolver('"'"'ana'"'"','"'"'A'"'"'),1))=={'"'"'id'"'"','"'"'titulo'"'"','"'"'estado'"'"'}; c.close(); print('"'"'DTO y alcance'"'"')'` | `DTO y alcance` | Oráculo adicional N-orm |
| 39 | `PYTHONPATH=codigo python3 -B -c 'import conexion as m; from modelo import preparar; assert m.revisar(m.BASE)==[]; assert '"'"'tls'"'"' in m.revisar({**m.BASE,'"'"'tls'"'"':'"'"'require'"'"'}); assert '"'"'pool_max'"'"' in m.revisar({**m.BASE,'"'"'pool_max'"'"':0}); print('"'"'baseline declarada'"'"')'` | `baseline declarada` | Oráculo adicional O-conexion |
| 40 | `PYTHONPATH=codigo python3 -B -c 'import funciones as m; from modelo import preparar; assert m.revisar(m.BASE)==[]; assert m.revisar({**m.BASE,'"'"'public_execute'"'"':True,'"'"'writable'"'"':('"'"'app'"'"',)})==['"'"'search_path'"'"','"'"'public'"'"']; print('"'"'privilegio y búsqueda'"'"')'` | `privilegio y búsqueda` | Oráculo adicional P-funciones |
| 41 | `PYTHONPATH=codigo python3 -B -c 'import auditoria as m; from modelo import preparar; import json; r=json.loads(m.evento('"'"'ana'"'"','"'"'firmar'"'"','"'"'PASA'"'"',2)); assert set(r)=={'"'"'actor'"'"','"'"'tenant'"'"','"'"'operacion'"'"','"'"'resultado'"'"','"'"'correlacion'"'"'} and r['"'"'tenant'"'"']=='"'"'A'"'"'; print('"'"'evento mínimo'"'"')'` | `evento mínimo` | Oráculo adicional Q-auditoria |
| 42 | `PYTHONPATH=codigo python3 -B -c 'import presupuesto as m; from modelo import preparar; assert m.admitir(100,50,31,5); assert not m.admitir(101,50,31,5); assert not m.admitir(100,50,31,6); print('"'"'fronteras de presupuesto'"'"')'` | `fronteras de presupuesto` | Oráculo adicional R-presupuesto |
| 43 | `PYTHONPATH=codigo python3 -B -c 'import respaldo as m; from modelo import preparar; r=m.ejemplo(); assert r=={'"'"'restaurado'"'"':True,'"'"'origen_cambio'"'"':True,'"'"'copia_independiente'"'"':True}; print('"'"'restore independiente'"'"')'` | `restore independiente` | Oráculo adicional S-respaldo |
| 44 | `PYTHONPATH=codigo python3 -B -c 'import migracion as m; from modelo import preparar; c=preparar(); exec("try:\n m.migrar(c,True)\nexcept RuntimeError: pass"); assert '"'"'revision'"'"' not in m.columnas(c); m.migrar(c); assert c.execute("SELECT count(*) FROM documento WHERE revision='"'"'v1'"'"'").fetchone()==(5,); c.close(); print('"'"'DDL rollback y commit'"'"')'` | `DDL rollback y commit` | Oráculo adicional T-migracion |
| 45 | `PYTHONPATH=codigo python3 -B -c 'import rag as m; from modelo import preparar; from identidad import resolver; c=preparar(); assert m.recuperar(c,resolver('"'"'ana'"'"','"'"'A'"'"'),'"'"'seguridad presupuesto'"'"',3)==[(1,1,1),(2,1,1)]; assert m.recuperar(c,resolver('"'"'ana'"'"','"'"'A'"'"'),'"'"'exclusivo'"'"',3)==[]; c.close(); print('"'"'ámbito antes de ranking'"'"')'` | `ámbito antes de ranking` | Oráculo adicional U-rag |
| 46 | `PYTHONPATH=codigo python3 -B -c 'import analitica as m; from modelo import preparar; from identidad import resolver; c=preparar(); assert m.resumen(c,resolver('"'"'ana'"'"','"'"'A'"'"'),2)==[('"'"'borrador'"'"',2)]; assert m.resumen(c,resolver('"'"'ana'"'"','"'"'A'"'"'),4)==[]; c.close(); print('"'"'agregados antes de publicar'"'"')'` | `agregados antes de publicar` | Oráculo adicional V-analitica |
| 47 | `PYTHONPATH=codigo python3 -B -c 'import errores as m; from modelo import preparar; assert m.traducir('"'"'40001'"'"')==(503,'"'"'REINTENTO_TRANSACCION'"'"'); assert m.traducir('"'"'42501'"'"')==(403,'"'"'DENEGADO'"'"'); assert m.traducir('"'"'x'"'"')==(500,'"'"'ERROR'"'"'); print('"'"'categorías y sin mensajes internos'"'"')'` | `categorías y sin mensajes internos` | Oráculo adicional W-errores |
| 48 | `PYTHONPATH=codigo python3 -B -c 'import integrador as m; from modelo import preparar; r=m.ejecutar(); assert r['"'"'locales_pasan'"'"']==10 and r['"'"'total'"'"']==15 and r['"'"'gate'"'"']=='"'"'PENDIENTE'"'"'; assert r['"'"'controles'"'"']['"'"'rls_postgresql'"'"']=='"'"'NO_EJECUTADO'"'"'; print('"'"'10/15, gate pendiente'"'"')'` | `10/15, gate pendiente` | Oráculo adicional X-integrador |

## Regresión por componente

| N.º | Comando | Resultado observado | Finalidad |
|---:|---|---|---|
| 49 | `python3 -B -m unittest discover -s tests -k Modelo -q` | `7 métodos · OK` | Casos de Modelo; buscar fallas explícitas |
| 50 | `python3 -B -m unittest discover -s tests -k Motor -q` | `4 métodos · OK` | Casos de Motor; buscar fallas explícitas |
| 51 | `python3 -B -m unittest discover -s tests -k Parametros -q` | `6 métodos · OK` | Casos de Parametros; buscar fallas explícitas |
| 52 | `python3 -B -m unittest discover -s tests -k Dinamica -q` | `7 métodos · OK` | Casos de Dinamica; buscar fallas explícitas |
| 53 | `python3 -B -m unittest discover -s tests -k Busqueda -q` | `6 métodos · OK` | Casos de Busqueda; buscar fallas explícitas |
| 54 | `python3 -B -m unittest discover -s tests -k Identidad -q` | `7 métodos · OK` | Casos de Identidad; buscar fallas explícitas |
| 55 | `python3 -B -m unittest discover -s tests -k Roles -q` | `7 métodos · OK` | Casos de Roles; buscar fallas explícitas |
| 56 | `python3 -B -m unittest discover -s tests -k RLS -q` | `7 métodos · OK` | Casos de RLS; buscar fallas explícitas |
| 57 | `python3 -B -m unittest discover -s tests -k Pool -q` | `4 métodos · OK` | Casos de Pool; buscar fallas explícitas |
| 58 | `python3 -B -m unittest discover -s tests -k Restricciones -q` | `5 métodos · OK` | Casos de Restricciones; buscar fallas explícitas |
| 59 | `python3 -B -m unittest discover -s tests -k Transacciones -q` | `8 métodos · OK` | Casos de Transacciones; buscar fallas explícitas |
| 60 | `python3 -B -m unittest discover -s tests -k Concurrencia -q` | `3 métodos · OK` | Casos de Concurrencia; buscar fallas explícitas |
| 61 | `python3 -B -m unittest discover -s tests -k Vistas -q` | `2 métodos · OK` | Casos de Vistas; buscar fallas explícitas |
| 62 | `python3 -B -m unittest discover -s tests -k ORM -q` | `5 métodos · OK` | Casos de ORM; buscar fallas explícitas |
| 63 | `python3 -B -m unittest discover -s tests -k Conexion -q` | `6 métodos · OK` | Casos de Conexion; buscar fallas explícitas |
| 64 | `python3 -B -m unittest discover -s tests -k Funciones -q` | `5 métodos · OK` | Casos de Funciones; buscar fallas explícitas |
| 65 | `python3 -B -m unittest discover -s tests -k Auditoria -q` | `4 métodos · OK` | Casos de Auditoria; buscar fallas explícitas |
| 66 | `python3 -B -m unittest discover -s tests -k Presupuesto -q` | `6 métodos · OK` | Casos de Presupuesto; buscar fallas explícitas |
| 67 | `python3 -B -m unittest discover -s tests -k Respaldo -q` | `3 métodos · OK` | Casos de Respaldo; buscar fallas explícitas |
| 68 | `python3 -B -m unittest discover -s tests -k Migracion -q` | `3 métodos · OK` | Casos de Migracion; buscar fallas explícitas |
| 69 | `python3 -B -m unittest discover -s tests -k RAG -q` | `5 métodos · OK` | Casos de RAG; buscar fallas explícitas |
| 70 | `python3 -B -m unittest discover -s tests -k Analitica -q` | `3 métodos · OK` | Casos de Analitica; buscar fallas explícitas |
| 71 | `python3 -B -m unittest discover -s tests -k Errores -q` | `5 métodos · OK` | Casos de Errores; buscar fallas explícitas |
| 72 | `python3 -B -m unittest discover -s tests -k Integrador -q` | `5 métodos · OK` | Casos de Integrador; buscar fallas explícitas |
| 73 | `python3 -B -m unittest discover -s tests -k Matriz -q` | `6 métodos · OK` | Casos de Matriz; buscar fallas explícitas |
| 74 | `python3 -B -m unittest discover -s tests -k Instantaneas -q` | `3 métodos · OK` | Casos de Instantaneas; buscar fallas explícitas |

## Regresión dirigida

| N.º | Comando | Resultado observado | Finalidad |
|---:|---|---|---|
| 75 | `python3 -B -m unittest discover -s tests -k test_apostrofe -q` | `1 métodos · OK` | Verificar test_apostrofe |
| 76 | `python3 -B -m unittest discover -s tests -k test_otro_tenant -q` | `1 métodos · OK` | Verificar test_otro_tenant |
| 77 | `python3 -B -m unittest discover -s tests -k test_firmas_matriz -q` | `1 métodos · OK` | Verificar test_firmas_matriz |
| 78 | `python3 -B -m unittest discover -s tests -k test_lecturas_por_actor_recurso -q` | `1 métodos · OK` | Verificar test_lecturas_por_actor_recurso |
| 79 | `python3 -B -m unittest discover -s tests -k test_fk_compuesta_matriz -q` | `1 métodos · OK` | Verificar test_fk_compuesta_matriz |
| 80 | `python3 -B -m unittest discover -s tests -k test_rls_modelo_matriz -q` | `1 métodos · OK` | Verificar test_rls_modelo_matriz |
| 81 | `python3 -B -m unittest discover -s tests -k test_parametros_matriz_titulos -q` | `1 métodos · OK` | Verificar test_parametros_matriz_titulos |
| 82 | `python3 -B -m unittest discover -s tests -k test_dinamica_cada_opcion -q` | `1 métodos · OK` | Verificar test_dinamica_cada_opcion |
| 83 | `python3 -B -m unittest discover -s tests -k test_rollback -q` | `2 métodos · OK` | Verificar test_rollback |
| 84 | `python3 -B -m unittest discover -s tests -k test_cas -q` | `1 métodos · OK` | Verificar test_cas |
| 85 | `python3 -B -m unittest discover -s tests -k test_repetir -q` | `1 métodos · OK` | Verificar test_repetir |
| 86 | `python3 -B -m unittest discover -s tests -k test_independencia -q` | `1 métodos · OK` | Verificar test_independencia |
| 87 | `python3 -B -m unittest discover -s tests -k test_sin_permisiva -q` | `1 métodos · OK` | Verificar test_sin_permisiva |
| 88 | `python3 -B -m unittest discover -s tests -k test_mover -q` | `1 métodos · OK` | Verificar test_mover |
| 89 | `python3 -B -m unittest discover -s tests -k test_revocado -q` | `1 métodos · OK` | Verificar test_revocado |
| 90 | `python3 -B -m unittest discover -s tests -k test_error -q` | `1 métodos · OK` | Verificar test_error |
| 91 | `python3 -B -m unittest discover -s tests -k test_gate -q` | `1 métodos · OK` | Verificar test_gate |
| 92 | `python3 -B -m unittest discover -s tests -k test_pg -q` | `1 métodos · OK` | Verificar test_pg |

## Entorno y revisión estática

| N.º | Comando | Resultado observado | Finalidad |
|---:|---|---|---|
| 93 | `python3 --version` | `Python 3.12.16` | Versión Python |
| 94 | `python3 -B -c 'import sqlite3; print(sqlite3.sqlite_version)'` | `3.55.0` | Versión SQLite |
| 95 | `python3 -B -c 'import sys; print(sys.implementation.name)'` | `cpython` | Implementación |
| 96 | `python3 -B -c 'from pathlib import Path; import ast; p=list(Path('"'"'codigo'"'"').glob('"'"'*.py'"'"')); [ast.parse(x.read_text()) for x in p]; print(len(p))'` | `24` | Parsear todos los programas sin bytecode |
| 97 | `bash -n postgresql/ejecutar-local.sh` | `` | Sólo sintaxis Bash; no ejecuta PG |
| 98 | `python3 -B -m unittest discover -s tests -q` | `132 métodos · OK` | Regresión completa |
| 99 | `python3 -B -c 'from pathlib import Path; print(len(list(Path('"'"'laboratorios'"'"').glob('"'"'*.md'"'"'))))'` | `24` | Inventario labs |
| 100 | `python3 -B -c 'from pathlib import Path; print(len(list(Path('"'"'postgresql'"'"').glob('"'"'*.sql'"'"'))))'` | `3` | Contar scripts PG no ejecutados |

**Total: 100 comandos distintos ejecutados con salida 0.** Varias entradas observan el mismo mecanismo; no equivalen a controles independientes.
