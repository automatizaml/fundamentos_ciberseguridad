# 07. DNS, nombres lógicos y registros de exposición

## Objetivos

Vincular nombres de servicio a objetos autorizados, interpretar registros, TTL y vistas, detectar información vencida/contradictoria mediante modelo offline. Sin consultas DNS.

## 1. Nombre no es servidor

DNS distribuye asociaciones de nombres a recursos: A (IPv4), AAAA (IPv6), CNAME (alias), MX, SRV, TXT y otros. Un nombre puede resolver a varios destinos, balanceador o CDN que no pertenecen a mismo titular. Mismo dominio puede cambiar destino y tener respuestas distintas internas/externas. Autorización de administrar zona no autoriza evaluar proveedores referenciados. El inventario de nombres usa documentación de objetos propios y exportaciones autorizadas; no recolectamos subdominios de terceros ni sondeamos destinos.

Para cada entrada: FQDN, tipo, dato, vista/entorno, TTL, fuente, hora, responsable, relación con servicio y asset. TTL es límite de caché, no vigencia contractual del activo. TTL bajo no garantiza actualización inmediata de todos los consumidores; diferenciar registro autoritativo y cacheado.

## 2. Ejemplo offline

```text
portal.lab.test.    CNAME edge.lab.test.      TTL 60
edge.lab.test.      A     192.0.2.10          TTL 60
edge.lab.test.      AAAA  2001:db8::10        TTL 30
```

Nombres reservados .test y direcciones de documentación, no servicio real. Observados en t=0, frescos mientras ahora-tomado<TTL. t=20 A y AAAA conocidos, t=40 AAAA vencida y A vigente, t=60 CNAME vencido. Vencido no NXDOMAIN: falta estado actual; no consultar otro servidor.

[dns_fixture.py](codigo/dns_fixture.py) valida nombres ASCII .test, normaliza case/punto final, solo A/AAAA/CNAME. Detecta alias conflictivo, ciclo y límite de 8 pasos. CNAME y otros datos coexistentes se consideran conflicto en perfil restringido; DNS real tiene reglas específicas, no implementa DNSSEC ni IDNA general. A con varias respuestas válidas conserva conjunto. Es inventario de relaciones a partir de captura ficticia, no resolver de red.

## 3. Deriva e inferencia

- A nuevo apunta a otro asset autorizado: registrar relación y revisar build/política de destino; no sustituir prueba anterior.
- AAAA agregado sin política IPv6: candidato de cobertura, no vulnerabilidad confirmada.
- CNAME hacia excluido: dependencia no evaluada; revisar contrato.
- FQDN apunta a balanceador: usar inventario del plano de control y flujos, no adivinar IP de backend.
- TTL vencido y no hay actualización: desconocido, no retirar servicio.
- Nombre reutilizado de servicio retirado: conservar relación de continuidad, no fusionar instancia antigua.

DNS no dice puerto, TCP, autenticación, certificado ni rutas de aplicación. A/AAAA indican destinos lógicos potenciales. No usar consultas públicas, registros de terceros o motores de búsqueda de activos como sustituto de autorización. Los fixtures son suficientes para enseñar relaciones y límites de inferencia.

## 4. DNS, TLS y proxy

Tres dimensiones: nombre esperado por cliente; DNS aporta destino; certificado contiene identidad y se valida; proxy selecciona servicio. Alias no cambia automáticamente SAN requerido: cliente debe validar nombre solicitado de acuerdo con protocolo. SNI selecciona contexto TLS antes de HTTP; Host/authority puede intervenir en ruta. Coherencia entre nombre, certificado, ruta y dueño. Autorizar una ruta lógica no permite evaluar cada destino del balanceador por separado.

**Práctica:** [Laboratorio F](laboratorios/F-dns.md). Repite A/AAAA con caducidad, crea ciclo simbólico. Distingue ausencia de dato de NXDOMAIN. **Fuentes:** R209, R215–R216. [Siguiente](08-docker.md).
