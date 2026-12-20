# Módulo 08 — Firewalls, VPN, proxies, segmentación y Zero Trust

[Inicio](../../README.md) · [Programa](../../docs/programa.md) · [Anterior: módulo 07](../07-enrutamiento/README.md)

**Nivel:** intermedio a avanzado. **Dedicación estimada:** 38–48 horas (teoría 16–20, prácticas 14–18, evaluación/repaso 8–10; no pilotada). Requisitos: módulos 04–07, Python 3.12 y terminal. Sin librerías externas ni privilegios para los programas. Herramientas de catálogos no son requisito.

¿Qué tráfico debe pasar, qué identidad debe autorizarse y cómo demostrar que una arquitectura bloquea operaciones no previstas sin romper las legítimas? Cerramos la parte II de redes con enfoque en VPS, SaaS, Linux, Docker y entornos industriales; combina mecanismos internos, modelos, configuración comentada, laboratorios y verificación.

## Resultados de aprendizaje

- Evaluar reglas por dirección, familia, cadena, protocolo, rango y orden; detectar cobertura total por regla previa y comprender estado.
- Distinguir hooks y prioridades de Netfilter; leer inventario UFW/firewalld, Windows y políticas cloud sin confundir configuraciones y pruebas.
- Comparar VPN, IPsec, WireGuard y overlay; razonar AllowedIPs, retorno, MTU y límites de confianza.
- Comprender forward/reverse proxy, terminación TLS, metadata del cliente, contrato host/path y controles WAF, cuotas, latencia y recursos.
- Diseñar segmentación, microsegmentación y política de Docker/Kubernetes; identificar caminos no previstos y diferencias de backend.
- Implementar decisión Zero Trust por sujeto, dispositivo, tenant, recurso, permiso y vigencia; distinguir PDP, PEP y autenticación real.
- Elaborar matriz de flujos, evidencias y pruebas positivas/negativas con seguridad OT y recuperación.

## Lecciones

| Lección | Núcleo |
|---|---|
| [8.1](01-principios-control.md) | Principios de control, defensa en profundidad, arquitectura SAD |
| [8.2](02-firewall-reglas.md) | ACL, reglas de filtrado, alcance, sombra y primer match |
| [8.3](03-firewall-estado.md) | Stateful y conntrack, estado TCP/UDP, expiración |
| [8.4](04-netfilter.md) | Hooks, nftables, iptables, prioridades, NAT y filtro |
| [8.5](05-firewalls-plataformas.md) | UFW, firewalld, Windows, macOS, cloud y exposición |
| [8.6](06-vpn.md) | IPsec/IKEv2, WireGuard, overlays, AllowedIPs, MTU |
| [8.7](07-proxies.md) | Forward/reverse proxy, TLS, rutas y metadata |
| [8.8](08-waf-limites.md) | WAF, token bucket, cuotas, disponibilidad |
| [8.9](09-segmentacion-contenedores.md) | Microsegmentación, Docker, Kubernetes, redes privadas |
| [8.10](10-zero-trust.md) | PDP/PEP, identidad, tenant, recursos, revocación |
| [8.11](11-ot.md) | Seguridad de OT, zonas, conductos y riesgo físico |
| [8.12](12-operacion.md) | Operación, correlación de eventos, evidencias y cambio controlado |

## Laboratorios

| Laboratorio | Código |
|---|---|
| [08-A — Firewall de primer match](laboratorios/08A-politica.md) | [politica.py](codigo/politica.py) |
| [08-B — Reglas ocultas](laboratorios/08B-auditoria.md) | [auditar_reglas.py](codigo/auditar_reglas.py) |
| [08-C — Estado y retorno](laboratorios/08C-estado.md) | [estado.py](codigo/estado.py) |
| [08-D — Segmentación](laboratorios/08D-segmentacion.md) | [segmentacion.py](codigo/segmentacion.py) |
| [08-E — AllowedIPs](laboratorios/08E-wireguard.md) | [wg_prefijos.py](codigo/wg_prefijos.py) |
| [08-F — Política de proxy](laboratorios/08F-proxy.md) | [proxy_politica.py](codigo/proxy_politica.py) |
| [08-G — Proxy HTTP loopback](laboratorios/08G-proxy-local.md) | [proxy_local.py](codigo/proxy_local.py) |
| [08-H — Token bucket](laboratorios/08H-limite.md) | [limite.py](codigo/limite.py) |
| [08-I — Zero Trust](laboratorios/08I-zero-trust.md) | [zero_trust.py](codigo/zero_trust.py) |
| [08-J — Inventario y eventos](laboratorios/08J-exposicion.md) | [exposicion.py](codigo/exposicion.py), [eventos.py](codigo/eventos.py) |
| [08-K — Arquitectura integradora](laboratorios/08K-arquitectura.md) | Diseño documental y regresión de modelos |

En esta carpeta:
```bash
python3 -B codigo/politica.py
python3 -B codigo/auditar_reglas.py
python3 -B codigo/estado.py
python3 -B codigo/segmentacion.py
python3 -B codigo/wg_prefijos.py
python3 -B codigo/proxy_politica.py
python3 -B codigo/proxy_local.py
python3 -B codigo/limite.py
python3 -B codigo/zero_trust.py
python3 -B codigo/exposicion.py
python3 -B codigo/eventos.py
python3 -B -m unittest discover -s tests -v
```

**Alcance:** diez programas son offline; proxy_local realiza HTTP real únicamente entre sus propios servidores y cliente en 127.0.0.1, puertos del SO, un intento por ejecución, timeout y cierre. No modificar binding. No configura proxy/servidor real, TLS, firewall, VPN, NAT, Docker, Kubernetes ni OT. No escaneo, captura viva, petición externa ni claves. Catálogos: consultas locales propias autorizadas, expresiones o lectura documental. No ejecutar comandos de cambio en esta unidad. Los fragmentos del anexo G son esquemáticos no desplegables.

## Anexos

446 ejemplos de consulta/expresión distribuidos en cinco catálogos; 12 recetas y cuatro patrones de diseño comentados.

- [A — Firewall Linux](anexos/A-linux.md): 115.
- [B — Windows y macOS](anexos/B-plataformas.md): 78.
- [C — VPN y túneles](anexos/C-vpn.md): 72.
- [D — Proxy y contenedores](anexos/D-proxy-contenedores.md): 93.
- [E — Python y cálculos](anexos/E-python.md): 88.
- [F — Recetas](anexos/F-recetas.md): 12.
- [G — Patrones declarativos](anexos/G-diseno-declarativo.md): 4, lectura, no aplicar.

## Evaluación y calidad

[Evaluación (100 puntos)](evaluacion.md) · [Soluciones y rúbrica](soluciones.md) · [Glosario](glosario.md) · [Registro de pruebas](registro-pruebas.md) · [Referencias R95–R111](../../docs/referencias.md).

Ejecutados los once programas con 99 pruebas automatizadas aprobadas, incluidos tres tests de HTTP local. Modelos no representan todas las capacidades de kernel/protocolos, ni verifican identidad criptográfica real. Catálogos no verificados exhaustivamente; no se ejecutaron reglas reales, túneles, Nginx, Docker, Kubernetes, Windows/macOS ni OT. No se ha pilotado duración. Próximo: [módulo 09 — matemáticas de la criptografía, probabilidad y entropía](../09-matematica-criptografica/README.md).
