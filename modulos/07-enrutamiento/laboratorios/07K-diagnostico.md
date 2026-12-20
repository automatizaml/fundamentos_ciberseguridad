# 07-K — Diagnóstico integrado por fases y regresión

[Índice](../README.md) · [Teoría](../12-vps-docker-diagnostico.md) · [Código](../codigo/diagnostico.py)

**Tiempo:** 90–120 min. Evidencias ficticias, consultas locales de solo lectura opcionales.
```bash
python3 -B codigo/diagnostico.py
python3 -B -m unittest discover -s tests -v
```
1. DNS y ruta True, TCP False, TLS/HTTP None: fallo_observado fase TCP, no causa. Propón listener, filtro, retorno, familia, namespace.
2. DNS/ruta/TCP/TLS True, HTTP False: aplicación/proxy; especificar significado HTTP False según contrato (modelo), no afirmar transporte falló. 
3. DNS True, ruta None: evidencia_incompleta. TCP False HTTP True mismo intento nuevo: inconsistente. Modelo ordenado HTTPS nuevo; no QUIC o reutilización.
4. Caso de negocio SAD: firma POST recibe 504 luego de enviar, no retry ciego; plantea estado operación e ID idempotencia, logs sin contenido. 
5. Consulta opcional rutas y sockets propios mediante anexos A/B, no red externa. Si netlink deniega, registra error. Documenta rutas de ida/retorno y política, no cambios.
6. Agrega test de frontera a módulo (LPM /32, NAT expiración o fragmentación), registra versión/conteo/resultado.
**Evidencia:** diagrama, matriz fase/evidencia/hipótesis/límite, prueba adicional, informe. 
