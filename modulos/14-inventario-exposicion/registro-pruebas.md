# Registro técnico de verificación — 20-12-2026

[Volver](README.md)

Entorno de desarrollo Linux x86_64, Python 3.12.16, iproute2 6.15.0. Biblioteca estándar; no requiere instalar paquetes para los modelos. D necesita Linux con /proc y utiliza ss si está disponible; la comprobación ss resultó afirmativa en el entorno de edición.

| Instrumento | Resultado comprobado |
|---|---|
| 17 programas originales | Todos ejecutados sin error |
| 17 bloques guiados de aserciones | Todos ejecutados sin error |
| Suite unittest | 142 casos distintos, aprobados sin saltos |
| Catálogos A/B/C | 64 + 74 + 59 = 197 expresiones evaluadas |
| Catálogo D | 104 comandos con retorno 0; filtros unittest con casos positivos |
| Catálogo E | 20 consultas documentadas, no ejecutadas |
| Catálogo F | 27 recetas de interpretación |
| Socket TCP propio | loopback=True, coincide=True, acepta=True, estado_kernel=0A, ss_coincide=True |
| Socket UDP propio | loopback=True, coincide=True, acepta=False, estado_kernel=07, ss_coincide=True |
| Integración JSON | Alcance desconocido, 1/3 cubiertos, 1 discrepancia y 1 sin observación |

Reproducir desde la raíz del módulo:

```bash
python3 -B -m unittest discover -s tests -v
python3 -B codigo/socket_local.py
python3 -B codigo/integrador.py
```

No se ejecutaron Docker, consultas a unidades systemd, servidores PostgreSQL/Nginx, APIs cloud, DNS en vivo, ni las consultas Windows/macOS. Las reglas, publicaciones y metadatos son modelos didácticos; no equivalen a un motor real o un inventario completo. No se conectaron sockets a otros endpoints ni se enviaron datos. No se evaluaron activos reales. Los tiempos de estudio son estimaciones no pilotadas.
