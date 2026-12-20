# Registro de pruebas — Módulo 08

[Índice](README.md) · [Suite](tests/test_controles.py)

**Fecha:** 20-12-2026. Linux x86_64 kernel 6.18.64; Python 3.12.16. Sin dependencias Python externas. iproute2 6.15.0 presente (versión consultada).

## Ejecución

Se ejecutaron individualmente los once programas (diez offline, uno HTTP loopback propio). Resultado observado de proxy_local.py:

```text
(200, b'backend-sintetico')
(404, b'fuera-de-contrato')
```

Comando de regresión:
```bash
python3 -B -m unittest discover -s tests -v
```
Resultado observado del segundo pase:
```text
Ran 99 tests in 4.030s

OK
```
El tiempo no es benchmark.

| Grupo | Pruebas | Alcance |
|---|---:|---|
| Politica | 13 | Familia, puertos, cadena, default, orden e inputs |
| Auditor | 9 | Cobertura total, conflicto, redundancia, parcial y contexto |
| Estado | 14 | Transiciones TCP, UDP, retorno, expiración/renovación, capacidad y zona |
| Segmentacion | 7 | Faltantes, prohibidos, extras, contradicción y zona |
| WireGuard | 9 | Prefijos v4/v6, LPM, origen, duplicados |
| Proxy | 9 | Peer, header de confianza, host, ruta, método, errores |
| Local | 3 | Dos servidores propios 127.0.0.1, 200/404 por host y ruta |
| Limite | 9 | Ráfaga, reposición, costo, capacidad, tiempo y retención |
| ZeroTrust | 11 | Permisos, tenant, sesión, identidad, MFA, postura y riesgo |
| Eventos | 8 | Esquema, dominios, duplicados, conteo, límite |
| Exposicion | 7 | Wildcard ambos, publicación, gestión, loopback, input |
| **Total** | **99/99** | **Aprobadas** |

Adicionalmente, se ejecutaron las 88 expresiones del anexo E en Python con las variables y contextos indicados, sin excepción. No se verificó exhaustivamente cada interpretación de catálogo de manera independiente.

## Límites reales

- nft, iptables, wg, conntrack, firewall-cmd, ufw, nginx, docker, kubectl y pwsh no estaban disponibles en el entorno. No se probaron comandos de esas herramientas ni Windows/macOS, IPsec real, OpenVPN, Tailscale, cloud, WAF, CNI u OT.
- No se modificaron interfaces, rutas, firewall, reglas, credenciales, túneles, contenedores o equipos. No escaneo ni captura viva ni tráfico externo de laboratorio. HTTP propio en 127.0.0.1 sin TLS ni autenticación real.
- No se verificó sintaxis de borradores de configuración con herramientas de despliegue; son fragmentos comentados no completos, para estudio, nunca copiar en producción.
- El modelo de estado no es conntrack real; el de WireGuard no implementa criptografía; PDP supone señales verificadas; proxy/límite no son componentes productivos; inventario no acredita exposición y el análisis de logs no certifica autenticidad.
- La duración no ha sido pilotada. La prueba técnica de código no equivale a aprobación editorial del módulo ni a validación de una infraestructura real.

Reproducir desde una copia limpia del módulo. Registrar versión, fecha, resultado, casos negativos añadidos. No ejecutar Docker, VPN o firewall para sustituir herramientas que faltan.
