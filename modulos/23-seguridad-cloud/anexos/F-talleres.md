# Anexo F — Ocho talleres integradores, con resultados razonados

[Índice](../README.md). Todos los casos son ficticios; son ejercicios de arquitectura y mecanismos locales, no evaluaciones de los productos o servidores de Luciano.

## 1. Del VPS único a un diseño con fronteras

Dibuja proxy público en red de aplicación, API privada, base de datos privada, worker documental aislado, red de administración separada y destino de backup con autoridad independiente. Asigna dueño de cada plano. Propón matriz: exterior→proxy 443, proxy→API 8443, API→DB 5432, worker→objeto 443; administración sólo por acceso temporal autorizado.

Solución: ni el puerto DB ni API se publican al exterior. La existencia de tráfico privado no prueba identidad; autentica servicio y comprueba los controles de host/contenedor del módulo 22. El backup writer no tiene facultad de borrar la retención. Prueba negativa cruzando exterior→DB en flujos.py y registra que la red se modeló sin paquetes reales.

## 2. IAM y federación de despliegue

Roles: api lectura/escritura de documentos de su scope; deployer cambios de versión sin descifrar; auditor consulta de metadatos; backup writer copia sin borrar; restaurador temporal. Usa iam.py, delegacion.py y federacion.py. Simula solicitud correcta, explicit deny, expiración, audiencia equivocada.

Solución: la matriz base requiere allow y límites compatibles; un deny aplicable prevalece en el modelo. No copiar directamente como IAM de un proveedor. El token firmado Ed25519 prueba mensaje/clave/contexto en aula, no una sesión STS. Evidencia adicional: políticas reales y evaluación efectiva.

## 3. Enrutamiento y firewall de un SaaS

Usa 10.23.0.0/16 con 10.23.1.0/24 y 10.23.2.0/24; 10.23.1.128/25 es contenido de la primera, no sirve como otra subred disjunta. /24 tiene 256 direcciones matemáticas, /25 128, las reservadas dependen de proveedor. La ruta 10.23.2.0/24 prevalece frente a 10.23.0.0/16 para 10.23.2.5; 0.0.0.0/0 sólo si no otra coincidencia. Repite con cidr.py, rutas.py y firewall.py. Explica ACL stateless frente a SG con seguimiento; no supongas que IPv6 hereda NAT IPv4.

## 4. Firma digital y custodia de evidencia Firmatraza

Dataset: 3 tenants ficticios, cada uno con documentos y evidencia de firma. Identidades separadas, cifrado de sobre, referencia a versión KEK, backup inmutable, logs sin documento ni secreto, autorización por tenant. Verifica con objetos.py, envelope.py y retencion.py. Rewrap mantiene ciphertext original en el ejercicio. Cambio de AAD rechaza el acceso incluso si se conserva el objeto. Pero no demuestra validez jurídica de firma, gestión KMS ni WORM reales. El diseño debe conservar originales y prueba de restauración.

## 5. Deepquery: separar ingestión y consulta

El parser consume documento sintético, el índice/vector vive en red privada, API llama al modelo por destino allowlist con autenticación y validación TLS, y autorización antecede a recuperación. No usar credencial de administración en parser. Usa metadatos.py, egreso.py y flujos.py. Negativos: metadata desde aplicación normal, servicio no autorizado y destino sin TLS. Valida también límites de CPU/memoria y cuota según M22. Aislamiento de red no reemplaza filtro de seguridad multitenant en recuperación.

## 6. Odoo y consistencia DB/filestore

Caso ficticio: copia 02:00, incidente 02:18, última transacción confirmada 02:17. Pérdida máxima aproximada 18 minutos si no existe WAL utilizable después de la copia. Con RPO objetivo 15 minutos, falla. Restaurar: detección 10 min + aprovisionamiento 20 + datos 30 + validación 25 + conmutación 5 = 90 minutos, cumple RTO 120 si se mide desde inicio de interrupción y todas las fases son consecutivas. Usa continuidad.py y restore.py. El ejemplo SQLite restaura DB y archivo asociado de forma real, pero no demuestra restaurar Odoo/PostgreSQL, WAL/PITR ni filestore productivo. Revalidar permisos y transacciones de prueba sintéticas antes de reabrir.

## 7. HA y presupuesto operativo

Mes de 30 días: 43.200 minutos; 99,9% permite 43,2 minutos. Dos dependencias independientes en serie de 99,9% dan 99,8001% teórico; no basta que ambas tengan SLO individual 99,9%. Dos réplicas 99% independientes en paralelo dan 99,99% hipotético; un único DNS, control, cuenta o base rompe esa independencia. Costo ficticio mensual: 30 VM + 15 backup + 20 storage + 100 GB × 0,10 = 75 unidades; con 400 GB, 105 unidades. Un aviso a 80% de presupuesto de 100 unidades no corta el gasto. Ejecuta disponibilidad.py y presupuesto.py; no es una cotización.

## 8. Infraestructura como código y expediente de salida

Lee el plan JSON positivo y negativo, ejecuta plan.py, drift.py y state.py, identifica rechazo de DB pública y cambios no esperados. Diseña commit revisado, plan redacted y hash asociado, aprobación y bloqueo de concurrencia. Lee referencia/main.tf sin aplicar. El CLI no está presente. Completa gate.py: 31 verificaciones locales, 26 pendientes; conclusión PENDIENTE. Plan de migración: restaurar primero con aislamiento, validar tenant, DNS/TLS, métricas, ensayar reversión sin divergencia de escrituras. No publicar state ni planes reales.

Rúbrica común: 25% explicación de frontera, 25% resultado y control negativo, 25% evidencia/reproducibilidad, 25% límites y criterio de aceptación. Un ejercicio con datos reales, secretos o cambios no autorizados se detiene.
