# Lección 14 — Endpoints privados, DNS, TLS, VPN y acceso sin IP pública

[Índice](README.md) · [Anterior](13-segmentacion.md) · [Siguiente](15-metadata.md)

Un endpoint privado permite alcanzar un servicio mediante red privada de proveedor (por ejemplo PrivateLink, Private Endpoint, Private Service Connect según plataforma). El tráfico puede no atravesar Internet público, pero la configuración de DNS, route, roles y permisos de endpoint sigue siendo crítica. No confundir "private endpoint" con "public access disabled": a veces deben configurarse ambos y probar que el acceso público ya no funciona. Un servicio de objetos interno todavía autoriza operations IAM y TLS; acceso por IP privada no equivale a confianza. El costo, alcance, regiones, servicio y compatibilidad de endpoints dependen proveedor.

DNS split-horizon puede resolver nombre de servicio a dirección privada desde VPC y pública desde otro origen; resolver distinto no prueba que endpoint esté autorizado. Verifica nombre TLS y certificado, no deshabilitar verificación TLS para arreglar DNS. En TLS terminado en proxy, si tráfico upstream cruza frontera, decide TLS interno/mTLS según riesgo; un cert correcto no valida permiso de recurso. Para acceso remoto a VPS sin IP fija, una red overlay/VPN aprobada o solución de gestión del proveedor puede ofrecer canal autenticado; políticas de dispositivos/identidades y ruta de recuperación siguen necesarias. Evita exponer paneles o DB.

Caso: API necesita object store, indexador LLM autorizado y correo, DB no necesita conexión a Internet. Modelo egreso incluye actor, destino simbólico, puerto 443, TLS true. No hace DNS ni verifica certificados; para staging define servicio de fixture dentro de red propia, TLS y oráculo de éxito/denegación. No usar URLs reales ni abrir firewall de oficina. El módulo 8 trata VPN y proxies, 11 TLS. Un private endpoint mal configurado puede bloquear operación o permitir acceso que no esperabas: plan canario y backup.

## Práctica y evidencia

- [Laboratorio 12: egreso](laboratorios/12-egreso.md) · [Código](codigo/egreso.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R628, R629, R630 en el [catálogo de fuentes](../../docs/referencias.md).
