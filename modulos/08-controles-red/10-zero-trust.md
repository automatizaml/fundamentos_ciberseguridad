# 8.10 — Zero Trust: identidad, contexto, decisiones por recurso

[Índice](README.md) · [Anterior](09-segmentacion-contenedores.md) · [Siguiente](11-ot.md)

**Objetivos:** explicar arquitectura NIST SP 800-207, PDP/PEP, señales y reevaluación; implementar un motor de decisión por tenant/acción/recurso.

Zero Trust no significa no confiar en nada o eliminar controles de red. Significa no otorgar confianza implícita solo por estar en una ubicación de red u organización. Se concede acceso específico a recursos según identidad y política, con evaluación contextual, mínimo privilegio y protección de comunicaciones. No es un producto que se instala una vez. Requiere inventario, identidades de personas y workloads, gestión de dispositivos, información de amenazas y ciclo de vida. La autenticación demuestra identidad bajo ciertas garantías; autorización decide si esa identidad puede realizar una acción sobre recurso en contexto.

```mermaid
flowchart LR
 U[Sujeto / dispositivo] --> E[PEP]
 E --> A[Recurso]
 S[Identidad, postura, riesgo] --> PE[Policy Engine]
 PE --> PA[Policy Administrator]
 PA -. instrucciones .-> E
 E -. evidencia .-> PE
```

En NIST, Policy Engine toma decisión, Policy Administrator ejecuta decisiones sobre camino de comunicación según arquitectura; en conjunto son función de decisión de política (PDP), PEP habilita/monitoriza/termina acceso. Distinguir plano de control del plano de datos. En diferentes despliegues componentes pueden estar distribuidos o incorporados en gateway/app. Si PEP consulta PDP y recibe un allow, debe vincular decisión a sujeto, recurso, operación, vigencia y señales verificadas, no reutilizarla indiscriminadamente. Si PDP no disponible, definir política de fallo: para operaciones sensibles, fail closed suele ser requerido; disponibilidad de procesos críticos necesita diseño de continuidad y decisiones acotadas con riesgo formal, no bypass improvisado.

## Señales y políticas

| Atributo | Pregunta |
|---|---|
| Sujeto | ¿Identidad autenticada? ¿Proveedor y audiencia correctos? |
| Recurso | ¿ID, propietario, tenant y clasificación válidos? |
| Acción | ¿Leer, firmar, administrar? ¿Contrato de permiso? |
| Dispositivo | ¿Gestionado, posture vigente? |
| Sesión | ¿Expira o fue revocada? ¿Contexto de MFA? |
| Riesgo | ¿Señal válida, fresca, criterio de incertidumbre? |
| Red | ¿Contexto adicional? Nunca prueba exclusiva de confianza |

Un token de acceso puede contener claims, pero deben validarse emisor, audiencia, firma, expiración y demás requisitos del protocolo real. No decodificar solamente un JWT y creer sus campos. MFA es evidencia de autenticación, no autorización de recurso. Un proceso con identidad fuerte aún puede solicitar documento de otro tenant; el servidor toma tenant de identidad/contexto verificado, compara recurso real, no un parámetro aportado por cliente. En DB multitenant, autorización, RLS según arquitectura y permisos de rol pueden reforzar límites; no es suficiente filtrar una URL.

## Motor didáctico

[zero_trust.py](codigo/zero_trust.py) recibe Contexto y Recurso **supuestamente verificados**. No verifica tokens, identidad criptográfica, postura ni MFA reales. Aplica orden: identidad, sesión/revocación, tenant, riesgo (desconocido denegado), postura, permisos rol/acción/clase, MFA para firmar/administrar. Resultado booleano y motivo. El orden influye en qué motivo aparece; no exponer detalles innecesarios al cliente real. Los roles son ejemplos, no jerarquía automática; admin no tiene permiso firmar solo por llamarse admin. No evalúa relaciones finas por propietario dentro del mismo tenant; habría que añadirlas para documentos concretos si el contrato lo exige. Separar motor (PDP conceptual) de punto que evita ejecutar operación sin allow (PEP).

| Contexto | Operación | Resultado |
|---|---|---|
| Firmante empresa-a, MFA, postura, bajo riesgo, vigente | Firmar doc empresa-a | permitida |
| Mismo contexto | Leer doc empresa-b | denegada tenant |
| Mismo contexto t=120, expira=120 | Firmar | denegada sesión |
| Contexto sin MFA | Firmar | denegada mfa |
| Rol lector | Firmar | denegada permiso |
| Riesgo desconocido | Leer | denegada riesgo |

Una evaluación por solicitud es más precisa que confiar en TCP abierto, pero cachear puede tener costo y revocación. Diseñar expiración pequeña según riesgo, invalidar decisión tras revocación, reevaluar operaciones de alto valor y evitar decisiones compartidas entre tenants. No interpretar reevaluación «continua» como vigilancia absoluta; usar señales proporcionadas y minimización. En servicio de datos, estudiar tokens de workload y permisos DB, no reutilizar credenciales administrativas.

**Práctica:** [08-I](laboratorios/08I-zero-trust.md). **Fuentes:** R96, R108.
