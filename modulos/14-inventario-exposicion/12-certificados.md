# 12. Inventario de certificados, nombres y ciclo de renovación

## Objetivos

Asociar certificado público/metadata a endpoint lógico, calcular vigencia y umbral de renovación, distinguir inventario de validación X.509. Prerrequisitos módulos 11–12.

## 1. Activo criptográfico

Certificados, claves y mecanismos de confianza son activos con ciclo de vida propio. Inventariar certificado: fingerprint público o ID de almacén, nombre/SAN, emisor, serial, algoritmo, fecha notBefore/notAfter UTC, endpoint(s), ambiente, dueño, método renovación, fecha de observación, fuente, relación con ruta/proxy y referencia a custodia de clave. No guardar clave privada, passphrase ni dump de secret manager. Fingerprint identifica bytes del certificado; no demuestra confianza ni quién lo usa. Certificado renovado nuevo fingerprint, misma identidad lógica quizá; mantener relación.

La validez temporal no equivale a ruta de confianza, nombre, propósito, revocación ni control de clave. Un inventario tiene metadato vigencia separado de validación de handshake. El módulo 11 implementó PKI y TLS reales locales; aquí analizamos metadata ficticia, no conectamos servicios ni obtenemos certificados externos. No se buscan nombres en fuentes de terceros.

## 2. Cómputo de vigencia

Perfil de aula [certificados.py](codigo/certificados.py) toma Cert con SAN exactos .test, desde y hasta con zona y evidencia. Si no evidencia, sin evidencia; SAN esperado no figura, nombre no inventariado; corte anterior desde, aún no vigente; posterior hasta, vencido; diferencia hasta - corte <= umbral, renovación próxima; si no, vigencia metadata OK. El intervalo temporal X.509 se considera inclusivo en extremos para este cálculo, no implica conformidad completa.

Ejemplo C1: desde T0-5 días, hasta T0+10 días. Corte T0, umbral30: renovación próxima. Umbral5: metadata OK. Otra identidad: no inventariada. T0+11d: vencido. El código usa fechas aware UTC y no implementa comodines/SAN IP, CN, formatos DER, trust store, OCSP/CRL, validación de cadena, SNI o conexión. Para nombre DNS real aplicar reglas de identidad del protocolo (módulo 11, RFC 9525).

## 3. Relación temporal y renovación

En TLS, certificado en archivo podría ser nuevo pero proceso aún presenta anterior. Rotación efectiva puede depender de reload, balanceadores, réplicas, stores, renovación de CA/intermedias; debe confirmarse bajo plan de pruebas de objeto propio. No concluir que certificado desplegado cambió solo por ACME exitoso. Se guarda evidencia del certificado esperado y del observado en versión y corte. Si dos frontends muestran certificados distintos puede ser rotación gradual legítima o deriva; revisar política y alcance, no publicar identificadores reales.

Umbral de aviso es una decisión (por ejemplo 30 días para planificar), no parte de garantía criptográfica. Alertas deben tener responsable, canal y escalamiento; un certificado vencido puede producir indisponibilidad incluso sin pérdida de confidencialidad. Si certificado tiene SAN que cubre dominios múltiples, inventario relaciona todos desde titularidad conocida, no efectuar descubrimiento de dominios ajenos. Un nombre no inventariado en metadata puede requerir certificado diferente, no afirmar vulnerabilidad.

## 4. Criptoagilidad

Relacionar algoritmo y tamaño, dependencia de biblioteca/proveedor, certificados raíz/intermedios, plazo de conservación y riesgo postcuántico (módulo 12). Un certificado firmado con algoritmo A puede estar en TLS con acuerdo de clave B: inventariar ambos si corresponde, sin mezclarlos. Preparar responsables de migración y datos de prueba. Nunca exportar claves en inventario. La confianza del cliente depende de configuración de trust store y políticas efectivas; el inventario no valida esa configuración.

**Práctica:** [Laboratorio K](laboratorios/K-certificados.md). Calcula umbral temporal y nombre exacto, prueba fecha futura y evidencia ausente. Diseña ficha de certificado sin privada. **Fuentes:** R151–R168 y R222. [Siguiente](13-identidades-datos.md).
