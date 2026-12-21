# 20.04 — Contraseñas, salt, pepper y KDF de memoria

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L04-passwords.md) · [Código](codigo/passwords.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### De entropía humana a costo de verificación

La distribución de contraseñas humanas no es uniforme. El costo de adivinarlas no equivale a fuerza de SHA-256: un hash rápido puede comprobar muchas posibilidades offline si se expone su repositorio. Las KDF para contraseñas consumen tiempo y, scrypt/Argon2id, memoria configurable. No guardan contraseña recuperable. El salt es aleatorio, público y diferente por registro; dificulta precomputación y evita igualdad de representaciones entre cuentas. Guardar algoritmo, parámetros, versión, salt y digest. Un pepper, si se adopta, es secreto separado de la base (gestor de secretos), con plan de rotación y recuperación; no compensa parámetros débiles ni se reutiliza para otras finalidades.

Scrypt con N,r,p emplea aproximadamente 128*N*r bytes en componente dominante por derivación. N=16384 y r=8 implican unos 16 MiB más overhead. El fixture usa ese perfil para ejecución rápida: **no es recomendación productiva**. OWASP favorece Argon2id cuando disponible; presenta, entre otros, perfil mínimo de 19 MiB, dos iteraciones y paralelismo 1. Verificar referencia actual y ajustar a hardware, latencia y concurrencia, sin reducir por comodidad. En VPS con 512 MiB libres, 25 derivaciones de 20 MiB consumirían casi todo, sin overhead. Reserva memoria de procesos, controla trabajos en vuelo y backpressure. Benchmark con frases artificiales.

### Política y migración

NIST SP 800-63B-4 distingue contraseña como único factor (mínimo 15 caracteres) y parte de MFA (puede admitirse mínimo 8); requiere permitir longitud al menos 64, bloquea contraseñas comunes/comprometidas, evita composición arbitraria y cambios periódicos sin compromiso, facilita gestores y pegado. Aplica a su marco; adaptar al riesgo organizacional. Define Unicode y límites sin truncado silencioso. Migrar KDF requiere verificar primero la contraseña con registro anterior, emitir nuevo perfil fuerte y guardar transacción. Nunca loguear frase/digest. Para producción biblioteca mantenida con formato versionado, perfil validado y protección de intentos.

En passwords.py scrypt real crea dos salts; misma frase produce registros diferentes y frase distinta falla. La comparación constante cubre comparación, no todas las latencias de login. Perfil de registro rechazado si no reconocido; un perfil arbitrario puede consumir recursos. No usa Argon2id porque no se dispone de argon2-cffi; referencia teórica verificada, no prueba.

**Pregunta:** una KDF no sustituye MFA. Protege verificador almacenado; MFA reduce otros riesgos de autenticación. Ambas medidas complementan.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L04-passwords.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R385, R386, R387 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
