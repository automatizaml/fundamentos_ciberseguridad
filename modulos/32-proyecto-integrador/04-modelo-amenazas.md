# 04 · Modelado de amenazas y fronteras de confianza

Una frontera cambia quién puede asumir qué: Internet a proxy, proxy a API, API a DB, API a llaves y operador a copia. El acto de cruzarla requiere validar identidad, autorización, datos y error. Aplicar STRIDE por flujo y riesgo por escenario (módulos 17 y 30).

~~~mermaid
flowchart LR
    U[Cliente de prueba] -->|TLS localhost| E[Edge Nginx candidato]
    E -->|HTTP privado| A[API FastAPI]
    A -->|transacción y contexto| D[(SQLite local / PostgreSQL candidato)]
    A --> K[Llaves privadas]
    A --> M[Métricas agregadas]
    D --> B[Copia sellada]
    B --> Q[Restore cuarentena]
    L[Ledger de supresiones] --> Q
~~~

| Escenario | Control | Riesgo residual |
|---|---|---|
| sesión robada | TLS, vida corta, revocar | bearer válido hasta revocación/expiración |
| tenant malicioso | filtro de objeto, claves compuestas, RLS | cuenta DB comprometida puede fijar GUC |
| sustitución de bytes | AES-GCM AAD y CAS | atacante con claves y DB podría rehacer |
| arranca copia antigua | cuarentena, ledger, revocar sesiones | ledger ausente/desactualizado |
| carga JSON enorme | cota previa al parseo, concurrencia | lectura lenta y recursos de borde |
| dependencia alterada | versiones, lock, digest, SBOM | cadena de proveedor, vulnerabilidad no conocida |

El proyecto no explora sistemas ni desarrolla técnicas ofensivas. Los casos negativos son llamadas a nuestra API y fixtures. La regla de oro: anticipar mecanismo concreto, probar control al lado que lo ejecuta, observar limitación y actuar. Actualizar mapa al cambiar almacenamiento, proveedor de correo o modelo RAG.
