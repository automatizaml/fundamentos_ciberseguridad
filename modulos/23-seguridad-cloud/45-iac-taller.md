# Lección 45 — Taller IaC sin proveedores cloud: validación de intención y plan

[Índice](README.md) · [Anterior](44-migracion.md) · [Siguiente](46-integrador.md)

La carpeta referencia contiene main.tf autocontenido, terraform_data con provider integrado y entradas ficticias validadas. No incluye provider AWS/Azure/GCP/OCI, backend remoto, resource cloud, login, salida de secretos ni provisioner. Puede estudiarse sin ejecutar. En entorno Terraform >=1.4 con terraform_data y binario aprobado se propone init -backend=false, fmt -check, validate y plan -refresh=false -input=false, sólo en directorio privado desechable. Si solicita descarga o lectura externa, detener; no apply ni crear state operativo. No se ejecutó CLI en este entorno. OpenTofu compatibilidad depende edición; revisar antes de intentar. El archivo es ejemplo de modelado de intención, no una configuración de infraestructura desplegable.

Los inputs representan clasificación, region simbólica, db_publica boolean y encryption boolean. Validar que región pertenece al conjunto esperado y db privada/cifrada, con precondition de terraform_data; variables no son secretos. Un plan con cambio local no prueba firewall/encryption provider. La práctica plan.py usa contrato JSON reducido independiente; verifica cambio update aceptado cuando public=false y encrypted=true, reemplazo delete/create y faltantes bloqueados. Prueba clave duplicada y límite 8192 caracteres; no lee plan real. Verifica que plan good no tenga hallazgos y plan bad produce lista. No guardar export de plan real porque puede contener secretos.

Para adopción IaC real: revisar provider/version/lock, identidad exacta y backend, plan JSON con policy-aware schema y unknown; gate, review, ventana y retest. Este taller enseña diferencia configuración, artefacto plan y acción. Un linter cerrado no acredita producción ni Terraform.

## Práctica y evidencia

- [Laboratorio 23: plan](laboratorios/23-plan.md) · [Código](codigo/plan.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R662, R664, R665 en el [catálogo de fuentes](../../docs/referencias.md).
