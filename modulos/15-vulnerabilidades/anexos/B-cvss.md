# B — CVSS: cálculos y trazas

[Volver al módulo](../README.md)

Ejecutar desde la raíz del módulo, `PYTHONPATH=codigo python3 -Bi anexos/preparacion.py`. Pegar cada expresión por separado; evaluadas con Python 3.12. Datos inventados. No consultar feeds, sistemas o datos reales. Los outputs son representaciones Python; el redondeo mostrado no altera el modelo.

## Trazas 3.1

| Expresión | Resultado | Interpretación |
|---|---|---|
| `c3.trace(c3.V)['ISS']` | `Decimal('0.914816')` | Vector sintético, ISS |
| `c3.trace(c3.V)['impacto']` | `Decimal('5.87311872')` | Vector sintético, impacto |
| `c3.trace(c3.V)['explotabilidad']` | `Decimal('3.8870427750')` | Vector sintético, explotabilidad |
| `c3.trace(c3.V)['base']` | `Decimal('9.8')` | Vector sintético, base |
| `c3.trace(c3.V)['temporal']` | `Decimal('9.8')` | Vector sintético, temporal |
| `c3.trace(c3.V)['MISS']` | `Decimal('0.914816')` | Vector sintético, MISS |
| `c3.trace(c3.V)['impacto_mod']` | `Decimal('5.87311872')` | Vector sintético, impacto_mod |
| `c3.trace(c3.V)['explotabilidad_mod']` | `Decimal('3.8870427750')` | Vector sintético, explotabilidad_mod |
| `c3.trace(c3.V)['ambiental']` | `Decimal('9.8')` | Vector sintético, ambiental |
| `c3.trace(c3.V.replace('AV:N','AV:N'))['base']` | `Decimal('9.8')` | AV=N en mismo vector |
| `c3.trace(c3.V.replace('AV:N','AV:A'))['base']` | `Decimal('8.8')` | AV=A en mismo vector |
| `c3.trace(c3.V.replace('AV:N','AV:L'))['base']` | `Decimal('8.4')` | AV=L en mismo vector |
| `c3.trace(c3.V.replace('AV:N','AV:P'))['base']` | `Decimal('6.8')` | AV=P en mismo vector |
| `c3.trace(c3.V.replace('PR:N','PR:N').replace('S:U','S:U'))['base']` | `Decimal('9.8')` | Privilegios N, scope U |
| `c3.trace(c3.V.replace('PR:N','PR:N').replace('S:U','S:C'))['base']` | `Decimal('10')` | Privilegios N, scope C |
| `c3.trace(c3.V.replace('PR:N','PR:L').replace('S:U','S:U'))['base']` | `Decimal('8.8')` | Privilegios L, scope U |
| `c3.trace(c3.V.replace('PR:N','PR:L').replace('S:U','S:C'))['base']` | `Decimal('9.9')` | Privilegios L, scope C |
| `c3.trace(c3.V.replace('PR:N','PR:H').replace('S:U','S:U'))['base']` | `Decimal('7.2')` | Privilegios H, scope U |
| `c3.trace(c3.V.replace('PR:N','PR:H').replace('S:U','S:C'))['base']` | `Decimal('9.1')` | Privilegios H, scope C |
| `c3.trace(c3.V.replace('C:H/I:H/A:H','C:N/I:N/A:N'))['base']` | `Decimal('0')` | Impactos N/N/N |
| `c3.trace(c3.V.replace('C:H/I:H/A:H','C:H/I:N/A:N'))['base']` | `Decimal('7.5')` | Impactos H/N/N |
| `c3.trace(c3.V.replace('C:H/I:H/A:H','C:L/I:N/A:N'))['base']` | `Decimal('5.3')` | Impactos L/N/N |
| `c3.trace(c3.V.replace('C:H/I:H/A:H','C:H/I:H/A:N'))['base']` | `Decimal('9.1')` | Impactos H/H/N |
| `c3.trace(c3.V.replace('C:H/I:H/A:H','C:H/I:L/A:L'))['base']` | `Decimal('8.6')` | Impactos H/L/L |
| `c3.trace(c3.V.replace('C:H/I:H/A:H','C:L/I:L/A:L'))['base']` | `Decimal('7.3')` | Impactos L/L/L |
| `c3.trace(c3.V.replace('C:H/I:H/A:H','C:N/I:H/A:H'))['base']` | `Decimal('9.1')` | Impactos N/H/H |
| `c3.trace(c3.V.replace('C:H/I:H/A:H','C:N/I:N/A:H'))['base']` | `Decimal('7.5')` | Impactos N/N/H |

## Temporal y ambiental

| Expresión | Resultado | Interpretación |
|---|---|---|
| `c3.trace(c3.V+'/E:X')['temporal']` | `Decimal('9.8')` | Factor temporal E=X |
| `c3.trace(c3.V+'/E:H')['temporal']` | `Decimal('9.8')` | Factor temporal E=H |
| `c3.trace(c3.V+'/E:F')['temporal']` | `Decimal('9.6')` | Factor temporal E=F |
| `c3.trace(c3.V+'/E:P')['temporal']` | `Decimal('9.3')` | Factor temporal E=P |
| `c3.trace(c3.V+'/E:U')['temporal']` | `Decimal('9')` | Factor temporal E=U |
| `c3.trace(c3.V+'/RL:X')['temporal']` | `Decimal('9.8')` | Remediación X |
| `c3.trace(c3.V+'/RL:U')['temporal']` | `Decimal('9.8')` | Remediación U |
| `c3.trace(c3.V+'/RL:W')['temporal']` | `Decimal('9.6')` | Remediación W |
| `c3.trace(c3.V+'/RL:T')['temporal']` | `Decimal('9.5')` | Remediación T |
| `c3.trace(c3.V+'/RL:O')['temporal']` | `Decimal('9.4')` | Remediación O |
| `c3.trace(c3.V+'/RC:X')['temporal']` | `Decimal('9.8')` | Confianza reporte X |
| `c3.trace(c3.V+'/RC:C')['temporal']` | `Decimal('9.8')` | Confianza reporte C |
| `c3.trace(c3.V+'/RC:R')['temporal']` | `Decimal('9.5')` | Confianza reporte R |
| `c3.trace(c3.V+'/RC:U')['temporal']` | `Decimal('9.1')` | Confianza reporte U |
| `c3.trace(c3.V+'/CR:X/MAV:L')['ambiental']` | `Decimal('8.4')` | Requisito confidencialidad X |
| `c3.trace(c3.V+'/CR:H/MAV:L')['ambiental']` | `Decimal('8.4')` | Requisito confidencialidad H |
| `c3.trace(c3.V+'/CR:M/MAV:L')['ambiental']` | `Decimal('8.4')` | Requisito confidencialidad M |
| `c3.trace(c3.V+'/CR:L/MAV:L')['ambiental']` | `Decimal('8.1')` | Requisito confidencialidad L |
| `c3.trace(c3.V+'/E:F/RL:O/RC:C/CR:H/MAV:L')['MISS']` | `Decimal('0.915')` | Límite de subscore |
| `c3.trace(c3.V+'/E:F/RL:O/RC:C/CR:H/MAV:L')['ambiental']` | `Decimal('7.8')` | Doble redondeo |
| `c3.trace(c3.V+'/MC:N/MI:N/MA:N')['ambiental']` | `Decimal('0')` | Impactos modificados cero |
| `c3.trace(c3.V+'/MS:C')['impacto_mod']` | `Decimal('6.128026328809978417300208097374718033980725279592801870351967962599033')` | Scope modificado |

## Severidad y redondeo

| Expresión | Resultado | Interpretación |
|---|---|---|
| `c3.severidad(D('0'))` | `'ninguna'` | Frontera 0 |
| `c3.severidad(D('0.1'))` | `'baja'` | Frontera 0.1 |
| `c3.severidad(D('3.9'))` | `'baja'` | Frontera 3.9 |
| `c3.severidad(D('4'))` | `'media'` | Frontera 4 |
| `c3.severidad(D('6.9'))` | `'media'` | Frontera 6.9 |
| `c3.severidad(D('7'))` | `'alta'` | Frontera 7 |
| `c3.severidad(D('8.9'))` | `'alta'` | Frontera 8.9 |
| `c3.severidad(D('9'))` | `'critica'` | Frontera 9 |
| `c3.severidad(D('10'))` | `'critica'` | Frontera 10 |
| `c3.roundup(D('0'))` | `Decimal('0')` | Techo normativo con estabilización |
| `c3.roundup(D('0.01'))` | `Decimal('0.1')` | Techo normativo con estabilización |
| `c3.roundup(D('1.2'))` | `Decimal('1.2')` | Techo normativo con estabilización |
| `c3.roundup(D('4.00'))` | `Decimal('4')` | Techo normativo con estabilización |
| `c3.roundup(D('4.02'))` | `Decimal('4.1')` | Techo normativo con estabilización |
| `c3.roundup(D('9.999'))` | `Decimal('10')` | Techo normativo con estabilización |

## CVSS 4.0 sin puntuaciones (parser)

Para la interpolación numérica, véase [anexo G](G-cvss40-puntuacion.md).

| Expresión | Resultado | Interpretación |
|---|---|---|
| `c4.analizar(c4.V+'')` | `{'tipo': 'CVSS-B', 'macro': '001200', 'sin_impactos': False, 'score': None}` | Métricas agregadas ninguna |
| `c4.analizar(c4.V+'/E:A')` | `{'tipo': 'CVSS-BT', 'macro': '001200', 'sin_impactos': False, 'score': None}` | Métricas agregadas /E:A |
| `c4.analizar(c4.V+'/E:P')` | `{'tipo': 'CVSS-BT', 'macro': '001210', 'sin_impactos': False, 'score': None}` | Métricas agregadas /E:P |
| `c4.analizar(c4.V+'/E:U')` | `{'tipo': 'CVSS-BT', 'macro': '001220', 'sin_impactos': False, 'score': None}` | Métricas agregadas /E:U |
| `c4.analizar(c4.V+'/E:X')` | `{'tipo': 'CVSS-B', 'macro': '001200', 'sin_impactos': False, 'score': None}` | Métricas agregadas /E:X |
| `c4.analizar(c4.V+'/CR:H')` | `{'tipo': 'CVSS-BE', 'macro': '001200', 'sin_impactos': False, 'score': None}` | Métricas agregadas /CR:H |
| `c4.analizar(c4.V+'/CR:M')` | `{'tipo': 'CVSS-BE', 'macro': '001201', 'sin_impactos': False, 'score': None}` | Métricas agregadas /CR:M |
| `c4.analizar(c4.V+'/CR:L')` | `{'tipo': 'CVSS-BE', 'macro': '001201', 'sin_impactos': False, 'score': None}` | Métricas agregadas /CR:L |
| `c4.analizar(c4.V+'/E:P/CR:M')` | `{'tipo': 'CVSS-BTE', 'macro': '001211', 'sin_impactos': False, 'score': None}` | Métricas agregadas /E:P/CR:M |
| `c4.analizar(c4.V+'/MSI:S')` | `{'tipo': 'CVSS-BE', 'macro': '001000', 'sin_impactos': False, 'score': None}` | Métricas agregadas /MSI:S |
| `c4.analizar(c4.V+'/MSA:S')` | `{'tipo': 'CVSS-BE', 'macro': '001000', 'sin_impactos': False, 'score': None}` | Métricas agregadas /MSA:S |
| `c4.analizar(c4.V+'/MAV:L')` | `{'tipo': 'CVSS-BE', 'macro': '101200', 'sin_impactos': False, 'score': None}` | Métricas agregadas /MAV:L |
| `c4.analizar(c4.V+'/MPR:H')` | `{'tipo': 'CVSS-BE', 'macro': '101200', 'sin_impactos': False, 'score': None}` | Métricas agregadas /MPR:H |
| `c4.analizar(c4.V+'/MAT:P')` | `{'tipo': 'CVSS-BE', 'macro': '011200', 'sin_impactos': False, 'score': None}` | Métricas agregadas /MAT:P |
| `c4.analizar(c4.V+'/S:P')` | `{'tipo': 'CVSS-B', 'macro': '001200', 'sin_impactos': False, 'score': None}` | Métricas agregadas /S:P |
| `c4.analizar(c4.V+'/AU:Y')` | `{'tipo': 'CVSS-B', 'macro': '001200', 'sin_impactos': False, 'score': None}` | Métricas agregadas /AU:Y |
| `c4.analizar(c4.V+'/U:Red')` | `{'tipo': 'CVSS-B', 'macro': '001200', 'sin_impactos': False, 'score': None}` | Métricas agregadas /U:Red |
| `c4.efectivo(c4.parse(c4.V))['E']` | `'A'` | Default amenaza conservador |
| `c4.efectivo(c4.parse(c4.V))['CR']` | `'H'` | Default requisito |
| `c4.analizar(c4.V.replace('VC:H/VI:L','VC:N/VI:N'))['sin_impactos']` | `True` | Caso de impactos cero |
| `c4.analizar(c4.V)['score']` | `None` | Score no implementado |
| `c4.analizar(c4.V+'/S:P')['macro']==c4.analizar(c4.V)['macro']` | `True` | Supplemental no altera EQ |

**86 expresiones evaluadas.**
