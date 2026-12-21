# Registro técnico — 20-12-2026

[Volver al módulo](README.md)

Linux x86_64, Python 3.12.16, dpkg 1.22.22. Solo biblioteca estándar y comparaciones dpkg de seis pares ficticios. No instalación, internet, inventario del host, sockets, ejecución de explotación ni cambio de infraestructura.

| Verificación | Resultado |
|---|---|
| 17 programas Python originales | Ejecutados |
| 17 experimentos guiados de aserciones | Ejecutados |
| Suite unitaria | 149 pruebas sin saltos |
| Espacio base completo CVSS 3.1 | 2.592 combinaciones en una prueba; validez de rango y décimas |
| CVSS 3.1 ejemplos independientes | 6.4 y 3.1 concordantes con FIRST Examples secciones 3 y 4; ejemplo propio 9.8, 9.1, 7.8 |
| CVSS 4.0 | Parser, defaults, nomenclatura, EQ; no score ni validación con calculadora externa |
| dpkg | Seis comparaciones -1,-1,1,0,-1,-1, sin consulta o cambio de base de paquetes |
| Catálogos A/B/C | 80 + 86 + 80 = 246 expresiones evaluadas |
| Catálogo D | 108 comandos ejecutados |
| Catálogo E | 20 referencias no ejecutadas (11 consultas y 9 recursos) |
| Catálogo F | 33 recetas |
| Cartera integradora | 4 registros, 2 P1, 1 VALIDAR sin score, 1 P3 |

```bash
python3 -B -m unittest discover -s tests -v
python3 -B codigo/cvss31.py
python3 -B codigo/cvss40.py
python3 -B codigo/integrador.py
```

La prueba exhaustiva de combinaciones base verifica rango y granularidad, no compara todas contra referencia independiente. Fórmulas 3.1 base/temporal/ambiental de implementación didáctica; validar independientemente antes de uso operativo. CVSS 4.0 sin puntuación. No se consultaron feeds EPSS/KEV/CVE en vivo ni se analizaron vulnerabilidades actuales; los IDs LAB y señales son sintéticos. Los parsers de avisos y VEX no validan los esquemas de producción. No se ejecutaron Docker, Windows, PostgreSQL, consultas de paquetes o calculadores externos. Estimación temporal de estudio no pilotada.
