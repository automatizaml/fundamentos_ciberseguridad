# Glosario del módulo 06

| Término | Significado |
|---|---|
| 5-tupla | Protocolo, IP/puerto origen y destino en contexto |
| ACK | Acuse de transporte; en TCP próximo número esperado |
| ALPN | Negociación del protocolo de aplicación durante TLS |
| ARCOUNT | Conteo sección adicional DNS |
| BDP | Producto de ancho de banda por RTT, volumen ideal en vuelo |
| Bind | Asociación de socket a extremo local |
| BOOTP | Antecedente/estructura base de DHCPv4 |
| CNAME | Alias DNS a nombre canónico |
| Connection ID | Identificador opaco QUIC de conexión |
| CLOSE-WAIT | FIN remoto recibido, pendiente cierre local |
| cwnd | Ventana de congestión estimada por emisor |
| DORA | Discover, Offer, Request, ACK; adquisición inicial DHCPv4 |
| DHCP | Configuración dinámica de host |
| DNS | Sistema distribuido de nombres y RR |
| DNSSEC | Autenticidad/integridad de datos DNS firmados según cadena |
| DoH / DoT / DoQ | DNS sobre HTTPS / TLS / QUIC |
| ECN | Señalización explícita de congestión cuando negociada |
| ETag | Validador de representación HTTP |
| EDNS | Extensiones de DNS mediante OPT |
| EOF | Fin de flujo al leer TCP con longitud positiva |
| FIN | Marca fin de escritura TCP en un sentido |
| Framing | Delimitar unidades de protocolo sobre transporte |
| Head-of-line | Espera por unidad anterior faltante |
| HPACK / QPACK | Compresión de campos h2 / h3 |
| HTTP | Semántica de solicitudes y respuestas de aplicación |
| HTTPS | HTTP protegido por TLS, incluido QUIC para h3 |
| Idempotencia | Repetición con mismo efecto pretendido |
| ISN | Número inicial de secuencia TCP |
| Lease | Concesión de configuración por tiempo |
| Listen | Espera de conexiones TCP |
| MSS | Tamaño de carga TCP anunciado dentro de restricciones |
| MTU / PMTU | Tamaño máximo de unidad IP de enlace / camino |
| Namespace | Contexto aislado de recursos |
| NODATA | Nombre existe, no hay RR del tipo consultado según respuesta |
| NXDOMAIN | Nombre inexistente |
| PCAP | Archivo de registros de paquetes |
| PTO | Probe timeout en QUIC |
| Pseudoheader | Datos IP para checksum transporte |
| QUIC | Transporte seguro multiplexado sobre UDP |
| RA | Router Advertisement IPv6; en DNS flag Recursion Available según contexto |
| RD | Recursion Desired DNS |
| RCODE | Código de respuesta DNS |
| RDATA | Datos de registro DNS |
| RR / RRset | Registro recurso / conjunto del mismo nombre, tipo y clase |
| RST | Reset TCP |
| RTO | Retransmission timeout TCP |
| RTT | Tiempo ida y vuelta |
| rwnd | Ventana recepción anunciada |
| SACK | ACK selectivo TCP |
| SAN | Subject Alternative Name, nombre en certificado |
| SEQ | Secuencia TCP bytes |
| SNI | Server Name Indication TLS |
| SOA | Start of Authority de zona DNS |
| Socket | Abstracción de extremo de comunicación del SO |
| Stream | Flujo lógico de bytes, según protocolo |
| SYN | Sincronización de número de secuencia TCP |
| TC | Flag truncamiento DNS |
| T1/T2 | Momentos renovación/rebinding de DHCP |
| TIME-WAIT | Estado tras cierre TCP activo normal |
| TLS | Transport Layer Security |
| TLV | Código/tipo, longitud, valor (varía por protocolo) |
| TTL DNS | Tiempo de caché, distinto TTL IP |
| TTFB | Tiempo hasta primer byte según punto de medición |
| UDP | Protocolo de datagramas IP |
| Varint | Entero de longitud variable |
| WINDOW_UPDATE | Frame que anuncia crédito de flujo en HTTP/2; QUIC tiene mecanismos propios |
| 0-RTT | Datos tempranos en ciertas reanudaciones; riesgo replay |
