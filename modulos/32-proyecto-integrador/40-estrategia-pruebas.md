# 40 · Estrategia de pruebas, contratos, oráculos y cobertura

Pruebas unitarias aíslan función, integración conecta capas (DB, cifrado y dominio), ASGI valida rutas/middleware sin TCP, loopback ejercita servidor y TLS real. Staging añade servicios nativos, red, configuración, recursos y procedimientos. Ningún test local demuestra ausencia de vulnerabilidades. Una prueba positiva sola no prueba protección; una negativa sola puede bloquear también uso legítimo.

| Área | Oráculo positivo | Oráculo negativo |
|---|---|---|
| TLS | CA correcta conecta | CA desconocida rechaza |
| sesión | token válido /me | revocado, expirado, disabled |
| acceso | A obtiene doc A | B manager no obtiene A |
| integridad | AEAD descifra | nonce/AAD/tag no válidos |
| CAS | una actualización | segundo writer 409 |
| entrega | intención versión exacta | digest o versión distintos |
| restore | archivo nuevo y cuarentena | sobre alterado, overwrite, ledger inválido |
| supply | firma verifica | artefacto modificado o clave ajena |

Las pruebas generan fixtures de seed una vez y snapshots en memoria/disco temporal por test; no comparten cambios entre tests. Realizar regresión completa; una falla no se resuelve cambiando expectativa sin justificación. Agregar casos de borde y revisar contrato. ASGITransport no prueba normalización de cabeceras en Nginx, y TLS Uvicorn no prueba proxy Nginx. Estado nativo permanece abierto.
