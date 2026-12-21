# Anexo C — Catálogo de consultas y preflight (125 referencias NO ejecutadas)

[Índice](../README.md) · [Fuentes](../../../docs/referencias.md)

No hay evidencia de funcionamiento de CLI ni de equivalencia entre proveedores. Los comandos son referencias para una cuenta de aula propia y expresamente autorizada, nunca producción ni infraestructura ajena. No ejecutar en lote. Leer ayuda exacta, revisar versión, permisos de solo lectura, región/suscripción/proyecto, alcance y costo antes de cada consulta. Incluso las lecturas pueden generar logs, consumo y resultados sensibles. Detener si el contexto no es inequívoco. REGION, SUBS, PROYECTO, BUCKET, INSTANCIA, CLAVE, etc. son marcadores, no identificadores reales; reemplazar exclusivamente por recursos de laboratorio autorizados. Preconfigurar el contexto por procedimientos institucionales; no usar secretos en argumentos ni exportar tokens. Salidas pueden contener IDs o topología privada: redactar antes de almacenar. Consulta parcial no prueba seguridad. Un campo vacío no significa seguro: revisar permisos, nombres de campos, versión y semántica. El preflight IaC se limita al [HCL local](../referencia/README.md), sin apply ni provider externo.

| N.º | Plataforma | Comando orientativo | Qué verificar |
|---:|---|---|---|
| 1 | AWS | `aws --version` | Versión cliente |
| 2 | AWS | `aws ec2 describe-instances help` | Sintaxis local |
| 3 | AWS | `aws iam get-role help` | Sintaxis rol |
| 4 | AWS | `aws s3api get-bucket-encryption help` | Sintaxis cifrado |
| 5 | AWS | `aws kms describe-key help` | Sintaxis metadatos clave |
| 6 | AWS | `aws --profile aula23 sts get-caller-identity --query Account` | Confirmar contexto sin publicar ID |
| 7 | AWS | `aws --profile aula23 --region REGION ec2 describe-instances --instance-ids INSTANCIA --query 'Reservations[].Instances[].State.Name'` | Estado VM |
| 8 | AWS | `aws --profile aula23 --region REGION ec2 describe-instances --instance-ids INSTANCIA --query 'Reservations[].Instances[].MetadataOptions'` | Opciones metadata |
| 9 | AWS | `aws --profile aula23 --region REGION ec2 describe-instances --instance-ids INSTANCIA --query 'Reservations[].Instances[].NetworkInterfaces[].Association.PublicIp'` | Exposición IP |
| 10 | AWS | `aws --profile aula23 --region REGION ec2 describe-vpcs --vpc-ids VPC --query 'Vpcs[].CidrBlock'` | CIDR |
| 11 | AWS | `aws --profile aula23 --region REGION ec2 describe-subnets --subnet-ids SUBRED --query 'Subnets[].MapPublicIpOnLaunch'` | Asignación pública |
| 12 | AWS | `aws --profile aula23 --region REGION ec2 describe-subnets --subnet-ids SUBRED --query 'Subnets[].AvailabilityZone'` | Dominio fallo |
| 13 | AWS | `aws --profile aula23 --region REGION ec2 describe-route-tables --route-table-ids RUTA --query 'RouteTables[].Routes'` | Rutas de aula |
| 14 | AWS | `aws --profile aula23 --region REGION ec2 describe-security-groups --group-ids SG --query 'SecurityGroups[].IpPermissions'` | Ingreso |
| 15 | AWS | `aws --profile aula23 --region REGION ec2 describe-security-groups --group-ids SG --query 'SecurityGroups[].IpPermissionsEgress'` | Egreso |
| 16 | AWS | `aws --profile aula23 --region REGION ec2 describe-network-acls --network-acl-ids ACL --query 'NetworkAcls[].Entries'` | ACL stateless |
| 17 | AWS | `aws --profile aula23 --region REGION ec2 describe-volumes --volume-ids VOLUMEN --query 'Volumes[].Encrypted'` | Cifrado disco |
| 18 | AWS | `aws --profile aula23 --region REGION ec2 describe-snapshots --snapshot-ids SNAPSHOT --query 'Snapshots[].Encrypted'` | Cifrado snapshot |
| 19 | AWS | `aws --profile aula23 iam get-role --role-name aula23-api --query 'Role.MaxSessionDuration'` | Duración máxima |
| 20 | AWS | `aws --profile aula23 iam list-attached-role-policies --role-name aula23-api --query 'AttachedPolicies[].PolicyName'` | Políticas adjuntas |
| 21 | AWS | `aws --profile aula23 iam list-role-policies --role-name aula23-api --query PolicyNames` | Políticas inline |
| 22 | AWS | `aws --profile aula23 s3api get-bucket-encryption --bucket BUCKET --query ServerSideEncryptionConfiguration` | Cifrado por defecto |
| 23 | AWS | `aws --profile aula23 s3api get-bucket-versioning --bucket BUCKET --query Status` | Versionado |
| 24 | AWS | `aws --profile aula23 s3api get-public-access-block --bucket BUCKET --query PublicAccessBlockConfiguration` | Bloqueo acceso público |
| 25 | AWS | `aws --profile aula23 s3api get-bucket-policy-status --bucket BUCKET --query PolicyStatus.IsPublic` | Indicador de política pública |
| 26 | AWS | `aws --profile aula23 s3api get-object-lock-configuration --bucket BUCKET --query ObjectLockConfiguration` | Retención |
| 27 | AWS | `aws --profile aula23 s3api get-bucket-location --bucket BUCKET --query LocationConstraint` | Ubicación bucket |
| 28 | AWS | `aws --profile aula23 --region REGION kms describe-key --key-id CLAVE --query 'KeyMetadata.KeyState'` | Estado de clave |
| 29 | AWS | `aws --profile aula23 --region REGION kms get-key-rotation-status --key-id CLAVE --query KeyRotationEnabled` | Rotación |
| 30 | AWS | `aws --profile aula23 --region REGION secretsmanager describe-secret --secret-id aula23-db --query RotationEnabled` | Metadato rotación |
| 31 | AWS | `aws --profile aula23 --region REGION cloudtrail get-trail-status --name aula23-trail --query IsLogging` | Registro activo |
| 32 | AWS | `aws --profile aula23 --region REGION cloudwatch describe-alarms --alarm-names aula23-latencia --query 'MetricAlarms[].StateValue'` | Estado alarma |
| 33 | AWS | `aws --profile aula23 --region REGION backup describe-backup-vault --backup-vault-name aula23-vault --query Locked` | Vault lock |
| 34 | Azure | `az version` | Versión CLI |
| 35 | Azure | `az vm show --help` | Ayuda VM |
| 36 | Azure | `az network nsg show --help` | Ayuda NSG |
| 37 | Azure | `az storage account show --help` | Ayuda cuenta de almacenamiento |
| 38 | Azure | `az keyvault show --help` | Ayuda Key Vault |
| 39 | Azure | `az account show --query name -o tsv` | Contexto seleccionado |
| 40 | Azure | `az group show -n aula23-rg --subscription SUBS --query location -o tsv` | Ubicación grupo (no implica ubicación recursos) |
| 41 | Azure | `az vm show -g aula23-rg -n aula23-vm --subscription SUBS --query location` | Ubicación VM |
| 42 | Azure | `az vm show -g aula23-rg -n aula23-vm --subscription SUBS --query 'identity.type'` | Identidad administrada |
| 43 | Azure | `az vm show -g aula23-rg -n aula23-vm --subscription SUBS --query 'storageProfile.osDisk.managedDisk.storageAccountType'` | Tipo disco |
| 44 | Azure | `az disk show -g aula23-rg -n aula23-disk --subscription SUBS --query encryption.type` | Tipo cifrado disco |
| 45 | Azure | `az network vnet show -g aula23-rg -n aula23-vnet --subscription SUBS --query addressSpace.addressPrefixes` | Prefijos |
| 46 | Azure | `az network vnet subnet show -g aula23-rg --vnet-name aula23-vnet -n aula23-subnet --subscription SUBS --query addressPrefix` | Prefijo subred |
| 47 | Azure | `az network nsg show -g aula23-rg -n aula23-nsg --subscription SUBS --query 'securityRules[].{name:name,access:access,direction:direction,priority:priority}'` | Prioridad y decisión |
| 48 | Azure | `az network route-table show -g aula23-rg -n aula23-route --subscription SUBS --query 'routes[].{prefix:addressPrefix,next:nextHopType}'` | Rutas |
| 49 | Azure | `az network private-endpoint show -g aula23-rg -n aula23-pe --subscription SUBS --query provisioningState` | Endpoint privado |
| 50 | Azure | `az network public-ip show -g aula23-rg -n aula23-ip --subscription SUBS --query publicIPAllocationMethod` | Asignación IP |
| 51 | Azure | `az storage account show -g aula23-rg -n STORAGE --subscription SUBS --query allowBlobPublicAccess` | Acceso anónimo |
| 52 | Azure | `az storage account show -g aula23-rg -n STORAGE --subscription SUBS --query minimumTlsVersion` | TLS mínimo |
| 53 | Azure | `az storage account show -g aula23-rg -n STORAGE --subscription SUBS --query encryption.keySource` | Fuente clave |
| 54 | Azure | `az storage account show -g aula23-rg -n STORAGE --subscription SUBS --query publicNetworkAccess` | Red pública |
| 55 | Azure | `az storage account blob-service-properties show -g aula23-rg --account-name STORAGE --subscription SUBS --query isVersioningEnabled` | Versionado |
| 56 | Azure | `az storage account blob-service-properties show -g aula23-rg --account-name STORAGE --subscription SUBS --query deleteRetentionPolicy` | Retención borrado |
| 57 | Azure | `az keyvault show -g aula23-rg -n VAULT --subscription SUBS --query properties.enableRbacAuthorization` | Modo autorización |
| 58 | Azure | `az keyvault show -g aula23-rg -n VAULT --subscription SUBS --query properties.enablePurgeProtection` | Protección purge |
| 59 | Azure | `az keyvault show -g aula23-rg -n VAULT --subscription SUBS --query properties.publicNetworkAccess` | Red vault |
| 60 | Azure | `az role assignment list --scope SCOPE --subscription SUBS --query '[].roleDefinitionName'` | Roles en scope propio |
| 61 | Azure | `az monitor diagnostic-settings list --resource RESOURCE --subscription SUBS --query '[].name'` | Configuración de diagnóstico |
| 62 | Azure | `az monitor metrics alert show -g aula23-rg -n aula23-alert --subscription SUBS --query enabled` | Alerta habilitada |
| 63 | Azure | `az backup vault show -g aula23-rg -n aula23-backup --subscription SUBS --query properties.provisioningState` | Estado vault |
| 64 | GCP | `gcloud version` | Versión |
| 65 | GCP | `gcloud compute instances describe --help` | Ayuda máquina |
| 66 | GCP | `gcloud storage buckets describe --help` | Ayuda bucket |
| 67 | GCP | `gcloud kms keys describe --help` | Ayuda clave |
| 68 | GCP | `gcloud config get-value project` | Proyecto activo |
| 69 | GCP | `gcloud compute instances describe aula23-vm --zone=ZONA --project=PROYECTO --format='value(status)'` | Estado VM |
| 70 | GCP | `gcloud compute instances describe aula23-vm --zone=ZONA --project=PROYECTO --format='value(shieldedInstanceConfig.enableSecureBoot)'` | Secure Boot |
| 71 | GCP | `gcloud compute instances describe aula23-vm --zone=ZONA --project=PROYECTO --format='value(networkInterfaces[0].networkIP)'` | IP privada (no publicar) |
| 72 | GCP | `gcloud compute networks describe aula23-vpc --project=PROYECTO --format='value(autoCreateSubnetworks)'` | Modo subred |
| 73 | GCP | `gcloud compute networks subnets describe aula23-subnet --region=REGION --project=PROYECTO --format='value(ipCidrRange)'` | CIDR |
| 74 | GCP | `gcloud compute networks subnets describe aula23-subnet --region=REGION --project=PROYECTO --format='value(privateIpGoogleAccess)'` | Acceso privado APIs |
| 75 | GCP | `gcloud compute firewall-rules describe aula23-rule --project=PROYECTO --format='value(direction,priority,disabled)'` | Regla |
| 76 | GCP | `gcloud compute routes describe aula23-route --project=PROYECTO --format='value(destRange,priority)'` | Ruta |
| 77 | GCP | `gcloud compute disks describe aula23-disk --zone=ZONA --project=PROYECTO --format='value(status,type)'` | Disco |
| 78 | GCP | `gcloud compute snapshots describe aula23-snapshot --project=PROYECTO --format='value(status,storageLocations)'` | Ubicación snapshot |
| 79 | GCP | `gcloud storage buckets describe gs://BUCKET --project=PROYECTO --format='value(location)'` | Región |
| 80 | GCP | `gcloud storage buckets describe gs://BUCKET --project=PROYECTO --format='value(versioning_enabled)'` | Versionado |
| 81 | GCP | `gcloud storage buckets describe gs://BUCKET --project=PROYECTO --format='value(public_access_prevention)'` | Prevención acceso público |
| 82 | GCP | `gcloud storage buckets describe gs://BUCKET --project=PROYECTO --format='value(uniform_bucket_level_access)'` | IAM uniforme |
| 83 | GCP | `gcloud kms keys describe aula23-key --location=REGION --keyring=aula23-ring --project=PROYECTO --format='value(purpose,rotationPeriod)'` | Rotación |
| 84 | GCP | `gcloud secrets describe aula23-secret --project=PROYECTO --format='value(rotation.rotationPeriod)'` | Intervalo rotación |
| 85 | GCP | `gcloud iam service-accounts describe SA --project=PROYECTO --format='value(disabled)'` | Estado identidad |
| 86 | GCP | `gcloud projects get-iam-policy PROYECTO --flatten='bindings[]' --format='value(bindings.role)'` | Roles efectivos requieren más evidencia |
| 87 | GCP | `gcloud logging sinks describe aula23-sink --project=PROYECTO --format='value(disabled)'` | Exportación auditoría |
| 88 | GCP | `gcloud compute backend-services describe aula23-backend --global --project=PROYECTO --format='value(protocol,timeoutSec)'` | Backend |
| 89 | OCI | `oci --version` | Versión |
| 90 | OCI | `oci compute instance get --help` | Ayuda instancia |
| 91 | OCI | `oci network vcn get --help` | Ayuda VCN |
| 92 | OCI | `oci os bucket get --help` | Ayuda bucket |
| 93 | OCI | `oci kms management key get --help` | Ayuda KMS |
| 94 | OCI | `oci --profile AULA23 --region REGION compute instance get --instance-id INSTANCIA --query 'data."lifecycle-state"'` | Estado |
| 95 | OCI | `oci --profile AULA23 --region REGION compute instance get --instance-id INSTANCIA --query 'data."availability-domain"'` | Dominio |
| 96 | OCI | `oci --profile AULA23 --region REGION compute instance get --instance-id INSTANCIA --query 'data.shape'` | Forma |
| 97 | OCI | `oci --profile AULA23 --region REGION network vcn get --vcn-id VCN --query 'data."cidr-blocks"'` | CIDR |
| 98 | OCI | `oci --profile AULA23 --region REGION network subnet get --subnet-id SUBRED --query 'data."prohibit-public-ip-on-vnic"'` | IP pública |
| 99 | OCI | `oci --profile AULA23 --region REGION network route-table get --rt-id RUTA --query 'data."route-rules"[].destination'` | Destinos |
| 100 | OCI | `oci --profile AULA23 --region REGION network security-list get --security-list-id ACL --query 'data."ingress-security-rules"[]'` | Ingreso |
| 101 | OCI | `oci --profile AULA23 --region REGION network nsg get --nsg-id NSG --query 'data."lifecycle-state"'` | Estado NSG |
| 102 | OCI | `oci --profile AULA23 --region REGION network nsg rules list --nsg-id NSG --query 'data[].direction'` | Direcciones |
| 103 | OCI | `oci --profile AULA23 --region REGION bv volume get --volume-id VOLUMEN --query 'data."lifecycle-state"'` | Estado volumen |
| 104 | OCI | `oci --profile AULA23 --region REGION bv backup get --volume-backup-id SNAPSHOT --query 'data."lifecycle-state"'` | Estado backup |
| 105 | OCI | `oci --profile AULA23 --region REGION os bucket get --namespace-name NAMESPACE --bucket-name BUCKET --query 'data."public-access-type"'` | Visibilidad |
| 106 | OCI | `oci --profile AULA23 --region REGION os bucket get --namespace-name NAMESPACE --bucket-name BUCKET --query 'data.versioning'` | Versionado |
| 107 | OCI | `oci --profile AULA23 --region REGION os bucket get --namespace-name NAMESPACE --bucket-name BUCKET --query 'data."storage-tier"'` | Tier |
| 108 | OCI | `oci --profile AULA23 --region REGION os retention-rule list --namespace-name NAMESPACE --bucket-name BUCKET --query 'data[].duration'` | Duración reglas |
| 109 | OCI | `oci --profile AULA23 --region REGION iam compartment get --compartment-id COMPARTMENT --query 'data."lifecycle-state"'` | Compartimento |
| 110 | OCI | `oci --profile AULA23 --region REGION iam policy get --policy-id POLITICA --query 'data.name'` | Identidad política |
| 111 | OCI | `oci --profile AULA23 --region REGION vault secret get --secret-id SECRETO --query 'data."lifecycle-state"'` | Estado metadato, no bundle |
| 112 | IaC | `terraform version` | Versión |
| 113 | IaC | `terraform fmt -help` | Ayuda formato |
| 114 | IaC | `terraform validate -help` | Ayuda validación |
| 115 | IaC | `terraform plan -help` | Ayuda plan |
| 116 | IaC | `terraform providers -help` | Ayuda proveedores |
| 117 | IaC | `terraform fmt -check` | Formato del HCL local |
| 118 | IaC | `terraform init -backend=false -input=false` | Inicialización local sólo terraform_data |
| 119 | IaC | `terraform validate` | Validación del HCL local |
| 120 | IaC | `terraform providers` | Verificar sólo provider integrado |
| 121 | IaC | `terraform plan -refresh=false -input=false` | Plan local sin infraestructura |
| 122 | IaC | `terraform plan -refresh=false -input=false -var='db_publica=true'` | Negativo precondition |
| 123 | IaC | `terraform plan -refresh=false -input=false -var='encrypted=false'` | Negativo precondition |
| 124 | IaC | `tofu version` | Versión alternativa; revisar compatibilidad |
| 125 | IaC | `tofu validate -help` | Ayuda alternativa |
