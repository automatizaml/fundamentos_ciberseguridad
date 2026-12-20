# 10.10 — AEAD y ciclo de vida de nonce: unicidad, concurrencia y recuperación

[Índice](README.md) · [Anterior](09-chacha-poly.md) · [Siguiente](11-hkdf.md)

**Objetivos:** calcular riesgo de colisión y restricciones de perfil; diseñar estrategia de nonce para múltiples workers, backups y cifrado por objeto; probar fallo cerrado sin reutilizar nonces reales.

## 1. Nonce no es contraseña ni salt

Para GCM y ChaCha20-Poly1305, condición fundamental es no repetir nonce bajo una clave. No exige que nonce permanezca secreto. Un contador bien coordinado puede cumplir unicidad (además de límites del perfil); un azar seguro tiene probabilidad de colisión no cero. Un IV CBC convencional necesita impredecibilidad adicional; no generalizar toda IV/nonce a contador. Un salt de contraseña diversifica derivación y suele ser público; no debe usarse como clave ni confundirse con nonce. Una clave nueva independiente por cifrado acota reutilización dentro de esa clave. El modelo AEAD de aula crea DEK nueva por mensaje, usa nonce aleatorio de 12 bytes, no expone la clave fuera de memoria y nunca vuelve a cifrar con ella. El sobre en 10.15 envuelve esa DEK para leer después.

## 2. Cálculo de riesgo, no política universal

Para q extracciones independientes uniformes del espacio N=2^96, P(sin colisión)=∏_{i=0}^{q-1}(1−i/N), P(colisión)≈1−exp(−q(q−1)/(2N)) cuando q es pequeño respecto de N. En Python usar `-math.expm1(-lambda)` para evitar cancelación cuando λ diminuta. Para q=10^6, λ≈6,31·10^-18; para q=10^9, 6,31·10^-12. Esto es por **clave**, no por instalación sin separar claves. Con mil claves que cada una cifra q y que son independientes, la probabilidad de cualquier colisión de nonces bajo alguna clave se acota sumando riesgos por clave. No confundir colisión del nonce entre claves diferentes con repetición bajo misma clave; tampoco confundir esta probabilidad con cota total de seguridad GCM.

La norma GCM especifica restricciones para estrategias de IV deterministas y basadas en RBG, con condiciones de invocación y longitudes. No usar solamente una fórmula cumpleaños para elegir criptoperiodo. Revisar máxima longitud por mensaje, número de bloques/operaciones bajo clave y fallos de autenticar, perfil y biblioteca. Ejemplo hipotético de presupuesto interno: si servicio cifra 1000 mensajes/s con la misma clave, un límite organizacional más estricto de 10^8 operaciones se alcanza en 100000 s ≈27,8 h. No es un límite universal del estándar, sino ejercicio para dimensionar rotación. Riesgo de colisión aleatoria se calcula para q definido; un prefijo de 32 bits con contador 64 puede ser insuficiente si procesos eligen prefijo aleatorio frecuente; analizar ambos espacios y garantía de unicidad.

## 3. Fallos distribuidos

Tres workers con base compartida, cada uno inicia contador en 0 con misma K. Aunque los contadores sean únicos *dentro* de cada worker, no son globalmente únicos. Si reinicias, restauras snapshot o clonas contenedor con estado, repites prefijo y contador. Modelo educativo [nonce.py](codigo/nonce.py) da nonce simbólico de prefijo de 8 bytes y contador uint32; dos instancias con mismo prefijo producen el mismo primer nonce y muestran problema sin realizar cifrado. Se niega a emitir tras alcanzar límite. No es asignador real: no persistencia ni locks, no garantiza prefijos únicos y no se usa dentro de AEAD del curso.

Opciones de arquitectura:
- Un gestor de secuencias duradero asigna rangos disjuntos por clave o por epoch controlado. Reserva rango transaccionalmente **antes** de usarlo; un crash puede perder números, no reutilizarlos. Evitar wraparound y simultaneidad entre regiones mediante una coordinación explícita. Restauración debe crear epoch/clave nueva o comprobar continuidad fuera de snapshot.
- Una clave por objeto/registro, generada por fuente apropiada y usada para un único Seal; guardar DEK envuelta con objeto. Aumenta volumen de claves envueltas y llamadas a KMS, pero reduce dependencia de contadores globales y alcance si una DEK se expone. Un retry que reutiliza DEK y nonce para recifrar datos nuevos no cumple contrato: o reusar el sobre inmutable ya generado, o comenzar con nueva DEK.
- Un esquema de nonce aleatorio con presupuesto por clave y monitorización, según normas aplicables, implementación segura de fuente y supuestos. Si se generan muchos nonces o se clona el estado, evaluar factibilidad y rotación; no registrar valores de claves.

## 4. Sobre y transacciones

Un objeto de negocio tiene ID, versión y ciphertext. Al editar documento, crear nueva DEK y nonce, calcular AAD de ID+versión, persistir sobre completo en transacción o protocolo de staging;
actualizar puntero tras durabilidad, control de concurrencia y verificación. Mantener copias inmutables si se requiere auditoría. No sobrescribir un objeto y conservar tag anterior. Un proceso que descifra versión antigua validada puede seguir violando política (rollback); ver política de última versión y journal confiable. En descifrado, solo autenticar no impide replay. Las claves por objeto no ocultan longitud por sí solas. Para ficheros grandes, emplear formato streaming autenticado revisado, con orden, índice, longitud final, al menos autenticación de metadatos y detección de truncamiento; nunca dividir archivos en fragmentos AEAD con contador reiniciado o entregar parcial no autenticado.

**Laboratorio [10-I](laboratorios/10I-nonce.md):** verifica tres emisiones únicas, límite rechazado y reinicio que repetiría valor; calcula q=10^3,10^6,10^9. El cálculo de igualdad no realiza cifrado con nonce repetido. Diseña una recuperación de snapshot y política de notificación de uso anómalo. R134, R135, R137, R124.
