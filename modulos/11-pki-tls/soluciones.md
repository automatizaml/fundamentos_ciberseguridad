# Soluciones y rúbrica

Consulta después de completar la evaluación. Se valoran razonamiento, límites, una prueba negativa y la diferencia entre propiedad criptográfica y política de aplicación.

| Ítem | Criterio para puntaje completo |
|---:|---|
| 1 | Raíz local preconfiada; firma I por R y H por I; H privada en servidor, R/I custodiadas. Incluir R no otorga confianza. |
| 2 | Secuencia tag 0x30, longitud 6, inicio 2, fin 8; hijo INTEGER en offset 2, valor en offset 4=3, fin 5; hijo OCTET STRING offset 5, valor en offset 7=0x41, fin 8. Estructura no verifica firma. |
| 3 | BasicConstraints habilita CA; pathLen 0 prohíbe CA descendiente ordinaria, sin contar hoja; KU uso de clave, EKU propósito, SAN identidad tipada, AKI/SKI selección (no confianza). |
| 4 | CTA: firma CSR correcta más SAN autorizada; CA=true o SAN ajeno denegado. Ruta 3; sin I o R diferente, cero. Firma CSR no reemplaza autorización, ruta no se limita a firma. |
| 5 | portal.test no, api.portal.test sí, a.b.portal.test no, 127.0.0.1 sí por IP-ID (no DNS). Declara modelo y pruebas reales por separado. |
| 6 | CRL emisor, firma, ámbito, ventana, serial; OCSP éxito, CertID, emisor/respondedor autorizado, firma y ventana. GOOD/no listado no demuestra cumplimiento de todos los controles; unknown/timeout decisión explícita y alerta. |
| 7 | pending→ready→processing→valid/invalid, clave de cuenta firma JWS, hoja distinta, CSR PoP, autorizaciones prueban control, finalize verifica conjuntos. DNS global amplía impacto. |
| 8 | Inventario con dueño, ventana adaptada, automatización, validar cert/par/cadena/nombre, despliegue atómico, verificar huella efectiva y alertar sobre retraso. |
| 9 | Tipo 22, legacy 0303, longitud 4; mensaje handshake tipo 1 longitud 0 (sintético, no ClientHello válido). Registro no mensaje completo necesariamente; TCP flujo. |
| 10 | CH/SH en claro en flujo ordinario; key_share y suite; secretos handshake; EE, Cert, CV, Finished protegidos; valida ruta/nombre; CV firma contexto y transcript, Finished HMAC con finished_key. Cliente Finished y Cert/CV cuando requerido. |
| 11 | Early, derived, Extract ECDHE, c/s handshake secrets, master, c/s app tras ServerFinished. Etiqueta 00200e746c7331332066696e697368656400, nonce con diez ceros y aabb XOR 0102 = diez ceros y abb9. Vector completo verificado por Schedule. |
| 12 | TLS 1.2 suite incluye intercambio/firma; PRF/EMS vs HKDF, full 1.3 protege certificados. ECDHE y borrado favorecen PFS; PSK-only y 0-RTT limitan propiedades y permiten replay de early data. No habilitar legado. |
| 13 | Identidad referenciada por URI, SNI selección, SAN verificación, ALPN protocolo, Host/:authority routing; versión legacy vs efectiva. |
| 14 | O verifica local en tres clientes (s_client handshake sin HTTP); P verifica ruta positiva, falta I, wrong-name, CRL revocada. Return code del wrapper refleja coincidencia de expectativa. |
| 15 | A/read permitido, B/read/A/delete denegado tras handshake; falta cliente falla antes. RLS y permisos por recurso independiente. |
| 16 | Al menos edge, API, worker, DB, cada enlace con identidad esperada/ancla, mecanismo de autorización independiente. No confiar encabezados de cliente; upstream verify on con nombre correcto. Inventario y rotación por réplica. |
| 17 | Aislar, registrar no secretos, rotar, validar, desplegar, revocar y retirar permisos, retest, rollback solo material seguro. No deshabilitar controles. |

**Problema 11, cálculo:** aabb = 0xaa 0xbb; 0x0102 = 0x01 0x02. XOR: 0xab 0xb9. El resto, diez bytes, permanece cero. El nonce no es un nuevo secreto; su unicidad bajo la clave es crítica.

Puntúa cada ítem hasta su máximo: 100% si demuestra y explica; 50% si parcialmente correcto sin evidencia o sin distinguir capas; 0% si no responde o propone eludir control. Aplica las condiciones críticas de la evaluación antes de aprobar.
