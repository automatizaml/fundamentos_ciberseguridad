# 48 · Caso empresarial: RAG documental, agentes de IA y datos de terceros

**Competencia:** evaluar riesgos de ciclo de datos, decisiones de agentes, proveedores y continuidad de un servicio IA.

«Conocimiento Aula» es SaaS hipotético que ingiere documentos, los fragmenta, genera embeddings, indexa, recupera bajo permiso y genera respuesta; puede proponer acciones de herramientas. No representa arquitectura actual de Deepquery. Activos: documentos, metadatos, índices, permisos, configuración de retrieval, prompts, credenciales de servicio, evaluación y trazas minimizadas. El índice no es información libre: puede revelar relaciones o contenido; clasificación y retención dependen de fuente y uso.

## Escenarios de riesgo

| Evento | Consecuencia | Tratamiento y evidencia |
|---|---|---|
| retrieval no filtra tenant o ACL actualizado | fuga de información | filtros/autorización de extremo a extremo, pruebas cruzadas |
| salida afirma información no sustentada | decisión errónea | fuentes, evaluación, abstención/revisión según uso |
| documento incluye texto no confiable que influye en agente | acción no autorizada | separación datos/instrucciones, política de herramientas y aprobación |
| proveedor recibe datos fuera de finalidad acordada | incumplimiento o exposición | flujo y contratos, minimización, control egreso |
| índice no corresponde a versión documental | recuperación incorrecta | versionado, reconciliación y test |
| dependencia de LLM/proveedor | degradación o caída | alternativa definida, modo lectura/búsqueda, límites y revalidación |

No se ejecutan ataques ni prompts invasivos contra servicios. El módulo 20 trata controles con fixtures y no valida LLM real. No medir calidad de RAG solo con exactitud global: un caso de acceso cruzado es crítico aunque 99% de respuestas sean buenas. Define conjunto de evaluación autorizado, usuarios/roles, idiomas, tipo documento y actualización; preserva cobertura y rechazos legítimos. Métricas de privacidad no son solo «tasa de alucinación».

## Recuperación

DB conserva documentos/permisos; almacenamiento contiene fuentes; vector store índices derivados. Si reconstruir índice tarda 12 h y MBCO demanda búsqueda en 4 h, necesita instantánea consistente o estrategia de reconstrucción priorizada. Si se restaura punto antes de revocación de permiso, no se debe servir información obsoleta; reconciliar permisos y eventos antes de habilitar consultas. Un modo mínimo de búsqueda manual autorizada puede ser más seguro que generación sin validación. Un cambio de modelo/cloud altera calidad, costos y dependencia; dispara reevaluación.

## Ejercicio

Redacta BIA para consulta interna de RRHH y asistente de contratos; distingue si respuesta automática tiene impacto significativo sobre personas y cuándo requiere revisión humana/experta. Modela caída común de proveedor con caso documental; analiza dependencia y exposición de cartera con [dependencia](laboratorios/L13-dependencia.md). Completa SoA local para permisos, egreso, salida y trazabilidad sin afirmar seguridad real ni cumplimiento normativo.
