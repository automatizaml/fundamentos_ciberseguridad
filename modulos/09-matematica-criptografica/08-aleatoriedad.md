# 9.8 — Aleatoriedad, PRNG, CSPRNG, nonces y sesgo modular

[Índice](README.md) · [Anterior](07-entropia.md) · [Siguiente](09-colisiones.md)

**Objetivos:** distinguir fuente de ruido, acondicionamiento, DRBG y API, analizar sesgo modular y explicar requisitos de clave, nonce, salt e identificador.

## Capas de aleatoriedad

Una fuente física o de sistema aporta muestras de fenómenos cuya incertidumbre se debe evaluar. Acondicionamiento puede reducir sesgos y concentrar incertidumbre, no crea entropía de manera mágica. Un DRBG mantiene estado inicializado con datos de entropía; produce bits mediante transiciones deterministas y puede recibir nuevas entradas (reseed), según construcción. Un CSPRNG en uso correcto pretende impredecibilidad computacional y otras propiedades de seguridad de estado según diseño. No todos los PRNG son CSPRNG: Mersenne Twister de random en Python se diseña para simulación, no secretos. La misma semilla reproducirá resultados según algoritmo, versión y forma de llamada. Seguridad no es «difícil adivinar a ojo».

```mermaid
flowchart LR
 N[Fuente de ruido / entropía] --> C[Acondicionamiento]
 C --> D[Estado DRBG / RBG sistema]
 D --> API[API criptográfica]
 API --> A[Aplicación / biblioteca]
 N -. reseed según diseño .-> D
```

Las construcciones reales son más específicas que el diagrama: 90A Rev. 1 especifica generadores deterministas, 90B fuentes y 90C construcciones; al implementar o auditar usar versión aplicable y documentación de biblioteca/SO. No crear un RNG casero con time(), PID, MAC u operaciones aritméticas. No resembrar manualmente el RNG criptográfico con hora. Clonar VMs, restaurar snapshots, fork y arranque inicial tienen consideraciones de estado y fuentes: confiar en APIs/plataformas mantenidas y requisitos de biblioteca, no suponer que una prueba superficial resuelve riesgos.

## Requisitos según uso

| Valor | ¿Secreto? | Propiedad habitual | Advertencia |
|---|---|---|---|
| Clave | sí | entropía/impredecibilidad adecuada | ciclo de vida y protección, no log |
| Salt para KDF | normalmente no | distinguir instancias según esquema | no reemplaza costo de KDF ni contraseña |
| Nonce | típicamente no | unicidad o condición de protocolo | en AEAD depende del algoritmo y de la clave usada |
| IV | depende esquema | requisitos específicos (p.ej. impredecible o único) | no regla universal |
| UUID/ID | depende contrato | unicidad probabilística/identificación | no asumir secreto ni token de acceso |
| Token portador | sí | impredecibilidad, vigencia y alcance | no compartir, validar, revocar según diseño |

Nunca inferir que «aleatorio» satisface automáticamente unicidad requerida. Para nonce con espacio uniforme, existe riesgo de colisión que crece con mensajes; algunos protocolos prefieren contador bajo requisitos de persistencia, clave y contexto; seguir especificación, no improvisar. Un token textual puede codificar bytes (hex duplica longitud de octetos, base64 aumenta tamaño de caracteres según padding) sin cambiar incertidumbre de los bytes. Longitud debe ser explícita en API; no depender de default que puede cambiar.

## Sesgo de usar %

Supón 3 bits uniformes x∈{0..7}, queremos número uniforme 0..5. x mod6 genera:
 
| x | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| x mod6 | 0 | 1 | 2 | 3 | 4 | 5 | 0 | 1 |
 
p(0)=p(1)=2/8, otros=1/8. Bias surge porque 8 no divisible por6. Método conceptual rejection sampling: $L=U-(U\bmod N)$ para universo U y destino N. Aceptar solo x<L y aplicar x mod N; si no, volver a obtener muestra independiente uniforme. En ejemplo L=6, 6 y 7 rechazados, cada resultado al aceptar aparece una vez; prob aceptación6/8=0,75, número esperado de extracciones 1/0,75=4/3. En U=256,N=10, L=250, 6 descartados; cada salida aceptada tiene 25 preimágenes. Este razonamiento presupone muestras uniformes, independientes, no falla de fuente. Un muestreo de rechazo no arregla una fuente sesgada arbitraria.

[azar.py](codigo/azar.py) enumera universos pequeños (≤4096 valores), compara conteos sin generar claves. usa random.Random con semilla conocida solo para reproducibilidad, y secrets.token_bytes(16) y randbelow(6) para demostrar API del SO: solo longitud y condición de rango, bytes no persistidos ni revelados. No evalúa seguridad real, moneda ideal ni entropía del SO. Para decisiones de seguridad, secrets ofrece generación apropiada según documentación, pero diseñar producto exige tamaño, propósito, contexto y manejo de secretos; módulos 10–12 usarán bibliotecas soportadas. No publicar el valor aleatorio de un secreto ni copiarlo desde ejemplo.

**Consolidación:** calcula distribución y rechazo U=16,N=10, p aceptación, extracciones esperadas. ¿Por qué semilla fija está bien en test y mal para una clave? **Práctica:** [09-H](laboratorios/09H-azar.md). **Fuentes:** R119–R122.
