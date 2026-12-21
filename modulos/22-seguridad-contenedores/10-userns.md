# 10. User namespaces, subuid/subgid, root y rootless

[Índice](README.md) · [Anterior](09-pid1.md) · [Siguiente](11-cgroups.md)

**Objetivo observable:** explicar el mecanismo y sus límites; calcula 100000+10001=110001 y límite 165535 para rango de 65536.

Linux expresa identidad en UID/GID. En un user namespace, un rango interno puede traducirse a uno externo no privilegiado. Para el fixture 0 100000 65536, significa: UID 0 interno corresponde a 100000 externo; 10001 interno corresponde a 110001 externo; 65535 corresponde a 165535; 65536 fuera del intervalo no tiene mapeo. Un usuario root dentro de un namespace tiene capacidades con alcance de ese namespace y recursos gobernados por él, no necesariamente autoridad global. ¡No confundir el UID visible con derecho sobre el host!

Rootless Docker ejecuta daemon y contenedores sin privilegio root usando user namespaces y otros mecanismos. userns-remap en Engine rootful remapea identidades de contenedores; el daemon sigue privilegiado. Aplicar USER no-root en Dockerfile es otra capa distinta. Estas tres propiedades se combinan según compatibilidad; rootless no significa que el proceso no sea root dentro ni que un secreto del usuario host quede automáticamente protegido.

| Medida | Reduce | Pendiente |
|---|---|---|
| USER 10001 | privilegio runtime dentro | traducción host, kernel, mounts |
| userns-remap | mapeo UID interior/exterior | daemon rootful y compatibilidad |
| daemon rootless | autoridad global del daemon | recursos del usuario, red/storage/cgroups |
| VM separada | compartir kernel con otro dominio | hipervisor y servicio |

Rootless puede tener particularidades de red, recursos, AppArmor, almacenamiento y cgroup según versión; consulta docs y prueba en tu plataforma. No cambies /etc/subuid o /etc/subgid directamente en producción como experimento; un re-mapeo puede dejar volúmenes inaccesibles. Para migraciones revisa propietarios efectivos, backup, rutas, kernel, controladores, systemd y contexto; nunca arregles un fallo con permisos 0777 al volumen.

El código uidmap traduce rangos simbólicos y rechaza ausencia/ambigüedad; no crea namespaces ni modifica identidades reales.

## Consolidación práctica

Realiza el [laboratorio 08](laboratorios/08-uidmap.md) con [código original](codigo/uidmap.py). El ID 65536 está fuera; rangos superpuestos dan None. No escribas uid_map. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R530, R534, R535, en [referencias](../../docs/referencias.md).
