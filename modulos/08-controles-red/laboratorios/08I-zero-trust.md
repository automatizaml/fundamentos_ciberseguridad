# 08-I — Decisiones de identidad por recurso y tenant

[Índice](../README.md) · [Teoría](../10-zero-trust.md) · [Código](../codigo/zero_trust.py)

**Tiempo:** 90–120 min. Datos sintéticos; las señales de identidad/postura se suponen verificadas, no usar tokens reales.
```bash
python3 -B codigo/zero_trust.py
```
Resultados: (True, permitido), (False, tenant), (False, sesion). Usa dataclasses.replace en contexto de prueba para mfa=False, rol=lector, riesgo desconocido, dispositivo_gestionado=False, revocado=True. Predice motivo, explica orden; si hay múltiples fallos solo se informa primero. Prueba t=119 y t=120 en mismo contexto. Si admin intenta firmar, modelo no autoriza automáticamente. Añade test de operación dentro de tenant con rol no previsto. No uses la IP como sustituto de sujeto; agrega en diagrama PEP que ejecuta operación solo tras allow; decisión no vinculada a recurso no se cachea para otro tenant. Explica que motor no comprueba propietario individual dentro de tenant ni autentica señales; propone condición adicional y fuente confiable del dato.

Entrega matriz sujeto/tenant/rol/recurso/acción/señales/t/decisión y punto de aplicación. Los recursos no contienen datos reales. Recuperación: objetos locales descartados. No revocar credenciales reales.
