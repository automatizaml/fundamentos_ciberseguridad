# A — Validación, identidad y aplicabilidad

[Volver al módulo](../README.md)

Ejecutar desde la raíz del módulo, `PYTHONPATH=codigo python3 -Bi anexos/preparacion.py`. Pegar cada expresión por separado; evaluadas con Python 3.12. Datos inventados. No consultar feeds, sistemas o datos reales. Los outputs son representaciones Python; el redondeo mostrado no altera el modelo.

## Fronteras y autorización

| Expresión | Resultado | Interpretación |
|---|---|---|
| `l.longitud_valida(2,2,0)` | `True` | T=2, inicio=2, longitud=0 |
| `l.longitud_valida(5,2,3)` | `True` | T=5, inicio=2, longitud=3 |
| `l.longitud_valida(4,2,3)` | `False` | T=4, inicio=2, longitud=3 |
| `l.longitud_valida(35,2,33)` | `False` | T=35, inicio=2, longitud=33 |
| `l.longitud_valida(34,2,32)` | `True` | T=34, inicio=2, longitud=32 |
| `l.longitud_valida(5,6,0)` | `False` | T=5, inicio=6, longitud=0 |
| `l.longitud_valida(5,-1,0)` | `False` | T=5, inicio=-1, longitud=0 |
| `l.longitud_valida(5,2,-1)` | `False` | T=5, inicio=2, longitud=-1 |
| `l.longitud_valida(3,2,0)` | `True` | T=3, inicio=2, longitud=0 |
| `l.longitud_valida(0,0,0)` | `True` | T=0, inicio=0, longitud=0 |
| `a.permite(replace(ctx,roles=frozenset([])),replace(doc,tenant='T1',propietario='U1'))` | `False` | Rol [], tenant T1, dueño U1 |
| `a.permite(replace(ctx,roles=frozenset([])),replace(doc,tenant='T1',propietario='U2'))` | `False` | Rol [], tenant T1, dueño U2 |
| `a.permite(replace(ctx,roles=frozenset([])),replace(doc,tenant='T2',propietario='U1'))` | `False` | Rol [], tenant T2, dueño U1 |
| `a.permite(replace(ctx,roles=frozenset([])),replace(doc,tenant='T2',propietario='U2'))` | `False` | Rol [], tenant T2, dueño U2 |
| `a.permite(replace(ctx,roles=frozenset(['lector_equipo'])),replace(doc,tenant='T1',propietario='U1'))` | `True` | Rol ['lector_equipo'], tenant T1, dueño U1 |
| `a.permite(replace(ctx,roles=frozenset(['lector_equipo'])),replace(doc,tenant='T1',propietario='U2'))` | `True` | Rol ['lector_equipo'], tenant T1, dueño U2 |
| `a.permite(replace(ctx,roles=frozenset(['lector_equipo'])),replace(doc,tenant='T2',propietario='U1'))` | `False` | Rol ['lector_equipo'], tenant T2, dueño U1 |
| `a.permite(replace(ctx,roles=frozenset(['lector_equipo'])),replace(doc,tenant='T2',propietario='U2'))` | `False` | Rol ['lector_equipo'], tenant T2, dueño U2 |
| `a.permite(replace(ctx,roles=frozenset(['lector_propio'])),replace(doc,tenant='T1',propietario='U1'))` | `True` | Rol ['lector_propio'], tenant T1, dueño U1 |
| `a.permite(replace(ctx,roles=frozenset(['lector_propio'])),replace(doc,tenant='T1',propietario='U2'))` | `False` | Rol ['lector_propio'], tenant T1, dueño U2 |
| `a.permite(replace(ctx,roles=frozenset(['lector_propio'])),replace(doc,tenant='T2',propietario='U1'))` | `False` | Rol ['lector_propio'], tenant T2, dueño U1 |
| `a.permite(replace(ctx,roles=frozenset(['lector_propio'])),replace(doc,tenant='T2',propietario='U2'))` | `False` | Rol ['lector_propio'], tenant T2, dueño U2 |

## Identidad y versiones

| Expresión | Resultado | Interpretación |
|---|---|---|
| `r.demo()` | `{'LAB-0001': ('publicado', ('CNA-sim',)), 'LAB-0002': ('rechazado', ('CNA-sim',))}` | Estados de avisos LAB ficticios |
| `v.cmp('1.9.0','1.10.0')` | `-1` | Núcleo numérico |
| `v.cmp('1.2.0-rc.1','1.2.0')` | `-1` | Pre-release |
| `v.cmp('1.2.0-rc.9','1.2.0-rc.10')` | `-1` | Identificador numérico |
| `v.cmp('1.2.0-1','1.2.0-a')` | `-1` | Numérico precede no numérico |
| `v.cmp('1.2.0+a','1.2.0+b')` | `0` | Igual precedencia |
| `v.cmp('1.2.0-a','1.2.0-a.b')` | `-1` | Prefijo más corto |
| `v.parse('1.2.0-rc.1+lab')` | `((1, 2, 0), ('rc', '1'))` | Núcleo y prerelease |
| `v.demo()` | `['1.9.0', '1.10.0-rc.1', '1.10.0', '1.10.0+build']` | Orden lógico |
| `v.en_rango('0.9.0','1.0.0','1.3.0')` | `False` | Banda semiabierta para 0.9.0 |
| `v.en_rango('1.0.0','1.0.0','1.3.0')` | `True` | Banda semiabierta para 1.0.0 |
| `v.en_rango('1.2.0','1.0.0','1.3.0')` | `True` | Banda semiabierta para 1.2.0 |
| `v.en_rango('1.2.9','1.0.0','1.3.0')` | `True` | Banda semiabierta para 1.2.9 |
| `v.en_rango('1.3.0-rc.1','1.0.0','1.3.0')` | `True` | Banda semiabierta para 1.3.0-rc.1 |
| `v.en_rango('1.3.0','1.0.0','1.3.0')` | `False` | Banda semiabierta para 1.3.0 |
| `v.en_rango('1.3.1','1.0.0','1.3.0')` | `False` | Banda semiabierta para 1.3.1 |
| `v.en_rango('2.0.0','1.0.0','1.3.0')` | `False` | Banda semiabierta para 2.0.0 |
| `db.comparar(0)` | `-1` | dpkg fijo: par 1.2-1 / 1.2-2 |
| `db.comparar(1)` | `-1` | dpkg fijo: par 1.2~rc1-1 / 1.2-1 |
| `db.comparar(2)` | `1` | dpkg fijo: par 1:1.0-1 / 2.0-1 |
| `db.comparar(3)` | `0` | dpkg fijo: par 1.2-1 / 1.2-1 |
| `db.comparar(4)` | `-1` | dpkg fijo: par 1.2-1ubuntu1 / 1.2-1ubuntu2 |
| `db.comparar(5)` | `-1` | dpkg fijo: par 1.2-1 / 1.2-1+deb12u1 |

## Aplicabilidad y VEX

| Expresión | Resultado | Interpretación |
|---|---|---|
| `ap.evaluar(replace(co,version='1.0.0'),ad,True)` | `'aplicable_segun_modelo'` | Versión 1.0.0; configuración True |
| `ap.evaluar(replace(co,version='1.0.0'),ad,False)` | `'condicion_ausente_observada'` | Versión 1.0.0; configuración False |
| `ap.evaluar(replace(co,version='1.0.0'),ad,None)` | `'indeterminado'` | Versión 1.0.0; configuración None |
| `ap.evaluar(replace(co,version='1.2.0'),ad,True)` | `'aplicable_segun_modelo'` | Versión 1.2.0; configuración True |
| `ap.evaluar(replace(co,version='1.2.0'),ad,False)` | `'condicion_ausente_observada'` | Versión 1.2.0; configuración False |
| `ap.evaluar(replace(co,version='1.2.0'),ad,None)` | `'indeterminado'` | Versión 1.2.0; configuración None |
| `ap.evaluar(replace(co,version='1.3.0'),ad,True)` | `'fuera_rango_declarado'` | Versión 1.3.0; configuración True |
| `ap.evaluar(replace(co,version='1.3.0'),ad,False)` | `'fuera_rango_declarado'` | Versión 1.3.0; configuración False |
| `ap.evaluar(replace(co,version='1.3.0'),ad,None)` | `'fuera_rango_declarado'` | Versión 1.3.0; configuración None |
| `ap.evaluar(replace(co,version=None),ad,True)` | `'indeterminado'` | Versión None; configuración True |
| `ap.evaluar(replace(co,version=None),ad,False)` | `'indeterminado'` | Versión None; configuración False |
| `ap.evaluar(replace(co,version=None),ad,None)` | `'indeterminado'` | Versión None; configuración None |
| `ap.evaluar(replace(co,build=None),ad,True)` | `'indeterminado'` | Build desconocido |
| `ap.evaluar(replace(co,producto='otro'),ad,True)` | `'identidad_no_coincide'` | No coincide identidad |
| `ap.evaluar(replace(co,version='1.3.0'),replace(ad,completo=False),True)` | `'indeterminado'` | Rango incompleto |
| `vx.revisar(va,va.id,'B2',vx.T0,timedelta(days=7),{'proveedor-lab'})` | `'no_aplica_a_identidad'` | Identidad distinta |
| `vx.revisar(replace(va,justificacion=''),va.id,'B1',vx.T0,timedelta(days=7),{'proveedor-lab'})` | `'indeterminado'` | Justificación ausente |
| `vx.revisar(va,va.id,'B1',vx.T0+timedelta(days=0),timedelta(days=7),{'proveedor-lab'})` | `'no_afectado'` | Antigüedad 0 días |
| `vx.revisar(va,va.id,'B1',vx.T0+timedelta(days=1),timedelta(days=7),{'proveedor-lab'})` | `'no_afectado'` | Antigüedad 1 días |
| `vx.revisar(va,va.id,'B1',vx.T0+timedelta(days=6),timedelta(days=7),{'proveedor-lab'})` | `'no_afectado'` | Antigüedad 6 días |
| `vx.revisar(va,va.id,'B1',vx.T0+timedelta(days=7),timedelta(days=7),{'proveedor-lab'})` | `'no_afectado'` | Antigüedad 7 días |
| `vx.revisar(va,va.id,'B1',vx.T0+timedelta(days=8),timedelta(days=7),{'proveedor-lab'})` | `'indeterminado'` | Antigüedad 8 días |
| `vx.revisar(va,va.id,'B1',vx.T0+timedelta(days=15),timedelta(days=7),{'proveedor-lab'})` | `'indeterminado'` | Antigüedad 15 días |

## SBOM y triage

| Expresión | Resultado | Interpretación |
|---|---|---|
| `sb.comparar(sa,sr)['estado']` | `'comparable'` | Mismo build |
| `sb.comparar(sa,sr)['version_distinta']` | `('lib-a',)` | Discrepancia |
| `sb.comparar(sa,sr)['digests_distintos']` | `('lib-a',)` | Digest simbólico distinto |
| `sb.comparar(sa,sr)['sin_metadato']` | `()` | Campos faltantes |
| `sb.comparar(sa,sr)['ausente_runtime']` | `None` | Cobertura parcial |
| `sb.comparar(sa,sr)['adicional_runtime']` | `()` | Adicionales |
| `sb.comparar(sa,replace(sr,completa=True))['ausente_runtime']` | `('lib-b',)` | Variación de cobertura |
| `sb.comparar(sa,replace(sr,build='B2'))['estado']` | `'no_comparable'` | Build distinto |
| `len(tr.agrupar(tr.ejemplo()))` | `1` | Expedientes |
| `next(iter(tr.agrupar(tr.ejemplo()).values()))['estado']` | `'conflicto'` | Conflicto |
| `len(next(iter(tr.agrupar(tr.ejemplo()).values()))['observaciones'])` | `3` | Tres observaciones únicas |
| `next(iter(tr.agrupar(tr.ejemplo()[:1]).values()))['estado']` | `'indeterminado'` | Candidato no confirmado |

**80 expresiones evaluadas.**
