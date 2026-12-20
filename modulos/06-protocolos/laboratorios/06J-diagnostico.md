# 06-J — Latencia y diagnóstico integrado para un VPS/SaaS simulado

[Índice](../README.md) · [Teoría](../12-diagnostico-arquitectura.md) · [Código](../codigo/latencia.py)

**Tiempo:** 90–120 min. Trabaja con escenario ficticio SAD y marcadores sintéticos; consultas locales autorizadas opcionales. 
```bash
python3 -B codigo/latencia.py
python3 -B -m unittest discover -s tests -v
```
Salida: [18,30,30,80,20], total178; reutilizada [0,0,0,80,20], total100. La clave ttfb del programa representa intervalo después de TLS, NO time_starttransfer acumulado de curl. 
1. Caso B: marcas [0,3,20,55,455,500] ms. DNS3, TCP17, TLS35, tras TLS400, descarga45. No concluyas que 400=solo CPU. ¿Qué métricas de backend, proxy, DB y red pedirías?
2. Caso C: portal funciona por h2 pero no h3. Diferencia ALPN, UDP política, anuncio Alt-Svc/HTTPS RR según cliente, soporte versión y fallback; no modificar firewall. 
3. Caso D: HTTPS devuelve 504. Modela timeouts cliente/proxy/dependencia y operación no idempotente. Propón ID de correlación y gestión de estado sin publicar secretos. 
4. Dibuja arquitectura: cliente, DNS, HTTP proxy, app, DB, RAG. Tabla de flujos con dirección, finalidad, protocolo, trust y evidencia de autorización. Explica por qué el DB debe quedar privado en diseño. 
5. Observaciones opcionales: usa 2 comandos locales del anexo A/B en VM propia, redacta IP/MAC/PID. Si permisos bloquean, no escalarlos; registrarlo. Para curl, usa servidor 06-G manual y URL propia, con `--write-out` del anexo B. No generar carga. 
6. Suite: agrega una prueba de latencia negativa o checkout de contrato de DNS y vuelve a ejecutar. 
**Evidencia:** matriz hipótesis–evidencia–límite–siguiente paso, salida código y suite, diagrama y plan. Todo documental, no desplegar config.
