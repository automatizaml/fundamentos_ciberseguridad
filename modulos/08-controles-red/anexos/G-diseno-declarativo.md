# G — Patrones de configuración comentados (no desplegables en producción)

[Índice](../README.md) · [VPN](../06-vpn.md) · [Proxy](../07-proxies.md) · [Segmentación](../09-segmentacion-contenedores.md)

Se estudia sintaxis y contrato, **no** se ejecutan estos fragmentos. No son configuraciones completas, no tienen infraestructura, imágenes, claves, certificados, interfaces ni DNS reales. No copiar a un VPS; no cargar, conectar, publicar ni desplegar. Antes de un cambio futuro en VM propia aislada, se deberá completar política de retorno, egress, IPv6, gestión, identidad, dependencias, observabilidad y recuperación y verificar versión.

## WireGuard: describir peer y prefijos

```ini
# Esquema parcial, no guardar como una configuración activa.
[Interface]
# Address = dirección interior del nodo, según arquitectura
# PrivateKey = clave secreta gestionada fuera de documentación
# ListenPort = puerto UDP según contrato

[Peer]
# PublicKey = clave pública de peer, validada fuera de este documento
AllowedIPs = 10.8.4.0/24, 2001:db8:8:4::/64
# Endpoint = transporte exterior aprobado, no se define aquí
```

Address y otras opciones de administración de rutas corresponden a herramientas como wg-quick; no confundir con sintaxis básica wg. La clave privada queda fuera de cualquier ejemplo. Este fragmento no habilita conexión ni demuestra identidad/autorización de app. Define política interior separada, incluyendo solo destinos/puertos requeridos y retorno; validar solapamiento con peers y redes locales.

## Reverse proxy Nginx: separar tramos

```nginx
# Esquema parcial de location, no cargar ni ejecutar.
# Falta server/TLS/hosts admitidos, autenticación, upstream real y política.
location = /salud {
    proxy_pass http://backend_ficticio;
    proxy_set_header Host portal.example.invalid;
    proxy_set_header X-Forwarded-For $remote_addr;
    proxy_connect_timeout 3s;
    proxy_read_timeout 10s;
}
```

Supone que $remote_addr representa peer de borde correcto y que este es primer proxy confiable; no copiar si hay otros intermediarios. El ejemplo HTTP interno no cifra ni verifica identidad; en diseño de producción con TLS al backend, establecer upstream HTTPS real, verificar su cadena y nombre mediante directivas apropiadas (proxy_ssl_verify, proxy_ssl_trusted_certificate, proxy_ssl_name/proxy_ssl_server_name según versión y arquitectura), no desactivar verificación para resolver errores. Los tiempos son hipótesis de aula, no recomendación universal. Location exacto limita ruta; no resuelve métodos, permisos, límites ni normalización global. Revisar virtual host por defecto y evitar que rutas alternativas expongan backend.

## Redes Compose: intención de aislamiento

```yaml
# Borrador sin imágenes, volúmenes, secrets ni ports; NO desplegable.
services:
  proxy:
    networks: [ingreso, app]
  api:
    networks: [app, datos]
  db:
    networks: [datos]
networks:
  ingreso: {}
  app:
    internal: true
  datos:
    internal: true
```

Proxy vincula ingreso y app, API app y datos. Db no participa de ingreso. No tiene puertos publicados; cliente externo no puede consumir un servicio con este boceto. Falta definir imágenes confiables, usuario, capacidades, TLS, autorización, backup, egress y publicación explícita si corresponde con reglas del backend correcto. Internal no sustituye política de workload: proxy también pertenece a ingreso, API conecta app y datos. No se debe confiar en un miembro multired por conectividad.

## NetworkPolicy: concepto de selección

```yaml
# Fragmento documental; no aplicar a un cluster.
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: sad-contrato-db
spec:
  podSelector:
    matchLabels:
      rol: datos
  policyTypes:
    - Ingress
  ingress:
    - from:
        - podSelector:
            matchLabels:
              rol: app
      ports:
        - protocol: TCP
          port: 5432
```

Por namespace de la política, permite ingreso al pod seleccionado desde pods seleccionados en el mismo namespace para TCP5432. Requiere CNI que implemente NetworkPolicy. Otras políticas pueden sumar permisos; si origen está aislado egress, necesita autorización de salida. No cubre DNS ni salida de DB, no valida RLS ni credenciales. Sin la etiqueta correcta o enforcement este texto no prueba aislamiento. No crear cluster ni ejecutar kubectl apply como parte del módulo.

## Ejercicio transversal

Marca cada línea como identidad, ruta, filtrado, proxy de aplicación, observabilidad o dependencia no cubierta. Explica dónde evitar un bypass de la **arquitectura** mediante controles y verificación de rutas autorizadas (no intentar sortear controles reales). Documenta decisiones de recuperación antes de cambios. Para inventario real usa catálogo D con contexto y permiso local. Referencias R91, R102, R106, R101, R110.
