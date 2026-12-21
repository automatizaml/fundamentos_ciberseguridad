# 17.19 — Quality gate, evidencia vinculada y criterios de excepción

[Índice](README.md) · [Laboratorio S](laboratorios/S-gate.md)

**Objetivo:** unir resultados a un artefacto verificable y evitar una aprobación automática por métricas incompletas.

Una compuerta de entrega no suma resultados sin contexto. Define controles obligatorios, evidencia esperada, artefacto, revisión y dueño de decisión. En la práctica, los controles no tienen igual naturaleza: una revisión de arquitectura, una prueba de unidad, un análisis estático y verificación de procedencia no son intercambiables. Un 90% de checks aprobados puede esconder una condición no negociable de identidad o acceso. Un build verificado para una revisión no autoriza una reconstrucción distinta.

gate.py fija diez controles: DFD, trazabilidad, configuración, SAST, SCA, SBOM, archivo, procedencia, CI/CD y contrato. Recibe lista de objetos Evidencia, cada uno ligado a revisión y artefacto mediante hashes de 64 hex. Comprueba que el candidato coincida, que cada control exista una vez y sin extras, que la evidencia se refiera al mismo par, y evalúa estados. La revisión de aula es el digest del manifiesto de fuentes, no un commit Git ni una firma. La compuerta no valida autenticidad de cada evidencia; presupone observaciones internas del ejercicio.

| Situación | Resultado |
|---|---|
| identidad inválida | IDENTIDAD_INVALIDA |
| candidato distinto | ARTEFACTO_DISTINTO |
| falta caso o hay duplicados | COBERTURA_INCOMPLETA |
| evidencia de otro artefacto | EVIDENCIA_DISTINTA |
| algún FALLA | DETENER |
| algún estado no PASA | PENDIENTE |
| todos PASA y sin aprobación | REVISION_HUMANA |
| todos PASA y aprobación simulada | CANDIDATO_SIMBOLICO |

Una etiqueta PASA se refiere a la propiedad y evidencia del control; no sustituye la procedencia del registro ni es una autorización para desplegar. La bandera aprobacion es un ejemplo didáctico de condición, no identidad ni aprobación criptográfica de una persona. No existe función de excepción automática en el programa. Si una organización necesita excepciones, definir control que permite excepción, riesgo residual, artefacto y alcance, fecha límite, mitigación y aprobador independiente. Un caso crítico no debería aprobarse por una excepción global o indefinida. Es importante que expiración y cierre se verifiquen, no se queden en un documento.

## Separación de automatización y decisión

Los resultados deben ser reproducibles y auditablemente fijados. Si una herramienta falla por falta de acceso o datos, no marcar PASA. No presentar resultados de una versión anterior como evidencia actual; repetir procedimientos después de corregir. Documentar dependencias de controles y posible falsa correlación. En el pipeline de aula, ocho checks del modelo pasan, trazabilidad pendiente y procedencia bloqueada; por eso PENDIENTE. Ningún build ni artefacto se desplegó.

**Práctica:** usa evidencias sintéticas completas y luego elimina una, cambia un digest y cambia un estado a FALLA. Explica por qué aprobación True no permite saltar los controles. Referencias R255, R290, R291; módulo 16.
