# 15. Auditoría resistente a alteración: manifiestos, Merkle y exportación

**Objetivo:** comprobar integridad de conjuntos de evidencias, pruebas de inclusión y checkpoints, entender límites frente a administrador privilegiado. Referencia RFC 9162 y RFC 4998 (R168/R179).

## 1. Integridad de evento vs conjunto

La firma de un evento protege sus bytes. No demuestra que todos los eventos presentes sean todos los que existieron, ni que no se omitió aceptación o revocación. Si un operador puede borrar filas, la ausencia de una fila no deja evidencia criptográfica por sí sola. Encadenar digest de cada evento con el anterior ayuda a detectar modificación/reordenamiento dado un checkpoint confiable; si atacante puede reemplazar todos y recalcular digest, no ofrece garantía sin ancla independiente. Una bitácora append-only lógica necesita control de escritores, versiones, restricciones y auditoría; WORM real y separación de custodia requieren pruebas de infraestructura.

Merkle tree agrupa hojas hasheadas y nodos a partir de digest de hijos. Con n=8 hojas, árbol binario completo tiene 7 nodos internos, altura log2(8)=3; prueba de inclusión transmite tres hashes hermanos (96 bytes con SHA-256) más índice, tamaño y root/checkpoint. Verificador no necesita todas hojas si root auténtico. No confundir inclusión con completitud: no prueba que otros eventos no existan ni consistencia entre dos checkpoints (requires proof de consistencia/protocolo y política).

```text
                     Root
             /                 \
          H01                  H23
         /   \                 /   \
       H0    H1              H2    H3
       e0    e1              e2    e3
```

El perfil de laboratorio utiliza Hash(frame("hoja/v1",evento)) y Hash(frame("nodo/v1",a,b)), separación por dominio impide confundir hoja y par de nodos. Cuando número impar de elementos duplica último en su capa; esto difiere del algoritmo RFC 9162. Root con tres hojas [a,b,c] puede ser igual a root [a,b,c,c] según duplicación. Por eso checkpoint incluye explícitamente tamaño de árbol además de root bajo dominio firmado/sellado. Verificación de prueba necesita índice y tamaño, comprueba posición (par/impar, hermano izquierdo/derecho) y cuando una hoja duplicada artificialmente exige hermano idéntico. Si proof tiene elemento extra o falta uno, no aceptar. Nuestro programa no implementa transparencia de certificados ni prueba de consistencia. 
La raíz puede firmarse por clave de auditoría separada y sellarse externamente con TSA, custodia de tercero independiente o almacenamiento inmutable con políticas verificadas. Un servidor comprometido podría emitir root de datos falsos antes de checkpoint: diseño protege integridad posterior, no veracidad de entrada. Checkpoints periódicos acotan ventana de alteración indetectable, no eliminan omisiones antes de anclaje. Para logística de exportación, reportar primer/último IDs, tamaño, lotes y vínculo entre checkpoints según protocolo reconocido. Evitar exponer hash de evento de baja entropía en registro público sin análisis de privacidad.

## 2. Manifiesto y exportación reproducible

Un paquete verificable debe ser consumible por tercero independiente. Incluye original exacto y referencias/revisiones, firma(s) y certificados, tokens de tiempo y material de revocación, reporte técnico y versión de política, manifest de nombres/tamaños/hashes y sello de manifest si corresponde. Conserva artefactos según formato estándar (CMS, PDF, TS DER) y documentación de interpretación; no depender solo de pantalla actual o aplicación que puede discontinuarse. Si exportas un ZIP, el hash de ZIP cambia con compresión y metadatos; puedes firmar manifest de contenido exacto y también hash de paquete externo, o usar especificación reconocida. Validar rutas, tamaño, duplicados, symlinks y archivos extra antes de extraer; evitar path traversal y bombas de descompresión. La práctica archive.py no extrae ZIP ni lee filesystem; usa dict de nombres permitidos y bytes bounded.

Manifest JSON canónico enumera cada pieza con nombre, longitud y SHA256. Sello Ed25519 de servicio sobre frame dominio "archivo/v1" y bytes de manifest. Recomputar manifest de archivos recibidos y verificar firma del manifest contra pública confiable. Detecta modificado, faltante/agregado, nombres fuera de conjunto. No confundir manifiesto íntegro con contenido verdadero: "timestamp.tsr" podría ser bytes no válidos; cada pieza debe validarse por formato y política. En producción no confiar en clave pública incluida sin anclaje ni aceptar un informe de verificación emitido por el propio blob sin autenticar. 
En un esquema de LTV, incorporar evidencia de emisión, cadena/estado y tiempo, revisar antes de caducidad/obsolescencia, conservar original y añadir evidencia renovada sin reescribir. Si se migra storage, comparar manifests y verificar una muestra significativa; si hay discrepancia detener cambio, investigar/restaurar. Ensayar recuperar paquete desde backup sin depender de base original, y verificar con herramienta independiente y política guardada. El objetivo es reproducibilidad: hash y firmas históricas, no reconstruir un PDF parecido a partir de los campos actuales.

## 3. Arquitectura de servicio

Logs técnicos contienen IDs de operación, estado, código de error, latencia, política y referencias, no todo el documento ni secretos. Bitácora de negocio es evidencia separada, con segregación de funciones y acceso por tenant/rol. Auditar exportaciones y cambios de política. Separar roles administrador de BD, custodio de firma, verificador y auditor, y usar alertas por saltos de secuencia, fallos de sellado, divergencia de digest y restauración. RLS y claves por tenant o servicio de acuerdo con entorno. No transferir datos laborales a un índice RAG por conveniencia; filtros y permisos por documento/recurso, no indexar claves o tokens. 
Medidas: cobertura de evidencias por documento completo, proporción de exportaciones que verifican, tiempo hasta checkpoint, backlog de timestamps, ventanas de rotación, éxito de pruebas restauración y eventos de acceso no autorizado; cada métrica debe indicar muestra y período. Un valor 100% de prueba interna no demuestra ausencia de alteración externa.

**Práctica:** [O](laboratorios/O-merkle.md) y [P](laboratorios/P-archivo.md). Comprueba inclusión de tres eventos, cambia uno, confronta duplicación de última hoja y tamaño vinculado; valida paquete original y rechazos por faltante/modificado. Explica qué evidencia independiente necesitas frente a operador con control de todas las bases.
Siguiente: [riesgo cuántico](16-riesgo-cuantico.md).
