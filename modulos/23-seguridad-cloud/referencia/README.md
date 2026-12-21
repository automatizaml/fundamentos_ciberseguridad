# Taller Terraform de intención local (NO EJECUTADO)

Este archivo no tiene provider cloud, backend remoto ni credenciales. Usa terraform_data integrado (Terraform 1.4+; verificar binario y edición). No representa una VM, DB, cifrado o región real. En este entorno no se encontró Terraform/OpenTofu, por lo que tampoco se afirma validación sintáctica del HCL.

En directorio desechable propio sin credenciales, copiar únicamente main.tf y revisar configuración de CLI, variables, comandos y ausencia de providers externos. No ejecutar desde un proyecto real. Si binario o dependencias no están previamente disponibles, estudiar el ejemplo sin instalar. Sin red ni acceso a recursos. Protocolo propuesto:

~~~bash
terraform version
terraform init -backend=false -input=false
terraform fmt -check
terraform validate
terraform plan -refresh=false -input=false
terraform plan -refresh=false -input=false -var='db_publica=true'
terraform plan -refresh=false -input=false -var='encrypted=false'
~~~

Esperado no observado: validate acepta, plan positivo muestra únicamente terraform_data, negativo de DB pública o cifrado false devuelve error de precondition. Si flags no son compatibles, solicita acceso externo, init pide descarga o existe state, detente; no adaptar el ejemplo a un provider. NO apply, destroy, import ni force-unlock. No guardar plan/state real; no usar variables de secretos. Las pruebas locales de [plan.py](../codigo/plan.py) leen JSON ficticio de un contrato diferente, no export de este HCL. [Criterios staging](../anexos/E-staging.md).
