# Anexo F — 37 recetas de diagnóstico y decisión

[Índice](../README.md)

Aplicar a fixtures y modelos del módulo. El laboratorio indicado ofrece un oráculo local; la revisión real exige su propio alcance.

| Síntoma | Laboratorio | Acción e interpretación |
|---|---|---|
| Falta un destino en el DFD | A | Comparar extremos con inventario de nodos; corregir el modelo antes de evaluar. |
| Dos componentes con igual identificador | A | Unificar nomenclatura y probar duplicados; no sumar activos ambiguos. |
| Flujo mismo segmento | A/J | Separar frontera de proceso de frontera de zona; probar autorización igualmente. |
| Campo sensible en DTO | B/H | Comparar conjunto exacto de claves permitido; una lista de exclusión no es suficiente. |
| Finalidad indeterminada | B | Denegar selección; registrar finalidad y destinatario antes de ampliar campos. |
| Datos de otra organización | B/I | Comprobar ámbito entre actor, recurso y tarea; no aceptar un tenant de entrada como autoridad. |
| Amenaza sin flujo | C | Vincularla a componente o flujo real; mantener hipótesis no confirmada. |
| STRIDE sin propietario | C | Asignar responsable y requisito verificable; no cerrar por etiqueta. |
| Plausibilidad desconocida | D | Conservar INCIERTO; solicitar evidencia en lugar de asignar cero. |
| Riesgo residual sin retest | D | Mantener NO_VERIFICADO hasta prueba vinculada al candidato. |
| Requisito sin caso | E | Conservar denominador completo y registrar NO_EJECUTADO. |
| Prueba verde sin requisito | E | Revisar matriz; no añadir crédito duplicado. |
| Origen no permitido | F | Verificar esquema, host, puerto y método en la lista cerrada; no concluir autenticación. |
| Solicitud con credenciales | F | Separar CORS y autorización; verificar respuesta exacta sin wildcard. |
| Petición directa a API | G | No aceptar contexto reenviado sin canal de confianza; revisar segmentación efectiva. |
| Host o prefijo no reconocido | G | Comparar valores canónicos y rutas declaradas; rechazar ambigüedad. |
| Respuesta de capa servidor | H | Probar serialización exacta, no sólo lo visible en interfaz. |
| Permiso revocado en cola | I | Revalidar identidad y recurso cuando el worker consume, no sólo en enqueue. |
| Tarea manipulada | I | Verificar acción y contexto inmutable, volver a consultar política. |
| Arista de red faltante | J | Justificar necesidad y dirección; no abrir segmento completo. |
| Servicio publicó rutas adicionales | K | Contrastar contrato 200/404 local y DTO; no considerar prueba internet. |
| Cabecera ausente | K | Comparar valores y comprobar que su efecto depende del cliente real. |
| Rol privilegiado en configuración | L | Marcar baseline como fallida; revisar declarativa antes de aplicar cambio. |
| Secreto incrustado en configuración | L | No registrar su valor; reemplazar por mecanismo de referencia y evaluar rotación bajo procedimiento. |
| SAST sin coincidencias | M | Revisar alcance de reglas y cobertura de archivos; no afirmar ausencia de vulnerabilidades. |
| Catálogo de avisos no disponible | N | Marcar INDETERMINADO; evitar transformar ausencia de datos en aprobación. |
| Dependencia transitiva ausente | O | Conciliar grafo y lock; distinguir inventario y paquete ejecutado. |
| Build cambia entre repeticiones | P | Comparar metadatos, orden y manifiesto; no sustituir evidencia sin reconstruir. |
| ZIP con miembro distinto | P | Rechazar; verificar conjunto exacto, tamaños y hashes sin extraer. |
| Procedencia coincide pero no está autenticada | Q | Mantener BLOQUEADO; exigir verificador y raíz de confianza independiente. |
| Plan CI con permiso de escritura no esperado | R | Separar verificación y publicación; revisar permiso por etapa. |
| Digest candidato no coincide | S | No reutilizar evidencia; producir registro ligado a nuevo candidato. |
| Control no ejecutado | S/U | Mantener PENDIENTE; definir responsable, método y fecha de revisión. |
| Canary con muestra baja | T | No promover; acumular muestra apropiada y revisar relevancia. |
| Canary con fallo de aislamiento | T | Detener promoción independientemente de tasa de errores; investigar y decidir recuperación. |
| Migración incompatible o restore no verificado | T | NO_INICIAR; separar reversión de binario y recuperación de datos. |
| Suite verde y gate pendiente | U | Revisar estados por requisito: pruebas de modelo no reemplazan evidencia externa. |
