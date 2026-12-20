# 08-F — Contrato de reverse proxy y metadata confiable

[Índice](../README.md) · [Teoría](../07-proxies.md) · [Código](../codigo/proxy_politica.py)

**Tiempo:** 60–90 min. Offline, no red.
```bash
python3 -B codigo/proxy_politica.py
```
Caso externo: ignora IP aportada por cliente y conserva 198.51.100.4. Peer anterior autorizado 10.8.1.10: toma IP única porque se presupone que borde regenera metadata. Host otro.invalid →421. Crea matriz adicional: método POST (405), ruta inexistente (404), ruta fuera de formato (400), IP anterior inválida (400); un header no confiable no se interpreta. IPv6 peer de confianza válido. Repite sin cabecera desde peer confiable: en modelo conserva peer socket, no reconstruye cliente. Si esto no cumple tu contrato, documenta y añade una prueba para una política más estricta.

Diagrama de dos conexiones TLS hipotéticas, nombre de certificado/backend y punto de autorización real. Distingue identificación IP, token y tenant. No se implementa parser HTTP ni TLS. Entrega tabla de decisiones con motivo; no usar requests externos ni rutas adversariales en servidores reales.
