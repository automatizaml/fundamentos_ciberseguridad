# Lección 37 — AWS como caso de referencia: cuentas, IAM, VPC, EC2, S3 y KMS

[Índice](README.md) · [Anterior](36-incidentes.md) · [Siguiente](38-azure.md)

Mapa conceptual (no guía para crear recursos): Organizations/accounts/OUs y SCP/RCP para límites organizacionales; IAM roles/STS e IAM Identity Center para acceso, según configuración; VPC/subnets/route tables/SG/NACL; EC2 para VM, RDS para DB gestionada si apropiado; S3 para objetos; KMS/Secrets Manager; CloudTrail/Config/Security Hub; Backup y opciones de DR. La semántica exacta varía por región/cuenta/plan y servicio. No proporcionar ARN, account IDs o credenciales reales.

Diseño de ejemplo: cuenta sandbox aparte de producción; VPC edge/aplicación/datos; ALB o proxy autorizado, backend en privada, SG referencia de proxy a API y API a DB, rutas/ACL explícitas; object endpoint privado si requiere; IAM role workload con operaciones precisas, private bucket y key policy; logs central y backup con separación de autoridad. Evita root de cuenta para tareas cotidianas, MFA y recuperación. IAM permite policies resource y identity; no copiar wildcard Action:* Resource:* para resolver acceso; revisar explicit deny, SCP y boundary y trust y grants de KMS. AWS SG stateful, NACL stateless; no equivalentes completos a reglas UFW.

Para inspección autorizada, usa CLI preflight versión/contexto y consultas específicas por ID de fixture; una consulta puede tener costo/evento; no enumerar organización real ni pasar perfil default desconocido. Las referencias del anexo no se ejecutaron (AWS CLI no instalado aquí), jamás usar AWS credentials en laboratorios. Prueba negativa no ejecuta delete, usa simulación o un get de objeto sintético denegado en sandbox. Si no necesitas cloud gestionado para primer producto, compara VPS+backup externo según riesgo y equipo.

## Práctica y evidencia

- [Laboratorio 04: iam](laboratorios/04-iam.md) · [Código](codigo/iam.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R600, R607, R619, R643 en el [catálogo de fuentes](../../docs/referencias.md).
