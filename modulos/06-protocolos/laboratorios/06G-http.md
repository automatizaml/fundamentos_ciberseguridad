# 06-G — HTTP/1.1 real y semántica de respuestas

[Índice](../README.md) · [Teoría](../08-http-semantica.md) · [Código](../codigo/http_local.py)

**Tiempo:** 75–120 min. Servidor BaseHTTPRequestHandler de Python y cliente http.client propios, solo 127.0.0.1 puerto dinámico, respuestas constantes, sin servir archivos ni credenciales. No es servidor de producción. 

```bash
python3 -B codigo/http_local.py
```

| Caso | Estado | Content-Length | Bytes recibidos |
|---|---:|---:|---:|
| GET /health | 200 | 37 | 37 |
| HEAD /health | 200 | 37 | 0 |
| GET /ausente | 404 | 25 | 25 |
| POST /health | 405 | 18 | 18 |

Cache-Control no-store; 405 con Allow: GET, HEAD. Se usa HTTP/1.1 pero Connection close. No autenticación ni TLS por ser demo local. 
1. Explica diferencia HEAD con GET, 404 y 405; observa cuerpo JSON y no intentes parsear cuerpo HEAD vacío.
2. Código: servidor liga port0, thread atiende una conexión, cliente conecta con timeout, _enviar usa largo octetos y cierra. No lee POST arbitrario: casos de laboratorio fijos, servidor cierre; no usar en redes externas. No garantiza límite de tiempo total frente a peers hostiles.
3. **Opcional con curl:** en terminal A, `python3 -B codigo/http_local.py --manual`. Imprime URL exacta, espera máximo 60 s una solicitud. En terminal B copia la URL localhost impresa, sustituye PUERTO por el número observado:
```bash
curl -q --noproxy '*' --max-time 3 -sS -i http://127.0.0.1:PUERTO/health
```
Ejemplo probado: 200, 37 bytes JSON, no-store, servidor termina. Para otro comando inicia otra instancia (puerto nuevo). En Windows PowerShell usar curl.exe y comillas según terminal. No usar redirects, proxy o URL externa. 
4. Prueba HEAD con `curl -q --noproxy '*' --max-time 3 -sS -I http://127.0.0.1:PUERTO/health`. Predice largo y cuerpo. 
5. Propón para API ficticia GET /documentos (lectura autorizada), POST /firma (no reintentos ciegos por timeout), error 401/403 y 409. **Solo diseño**, no añadir endpoints de firma.
6. Explica 200 de proxy vs éxito negocio, TLS faltante en demo y privacidad.
**Evidencia:** tabla, prueba HTTP local, si usaste curl versión/salida mínima. Termina server (sale por sí mismo tras atender o espera; Ctrl+C si omitiste consulta).
