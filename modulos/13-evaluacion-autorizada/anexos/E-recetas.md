# Anexo E — 26 recetas de diagnóstico y decisión

Solo fixtures del módulo desde carpeta propia. Las pruebas vinculadas se ejecutaron; las decisiones en escenarios hipotéticos son procedimientos de diseño, no operaciones sobre infraestructura. Consultar los catálogos A–D para comandos y expresiones. Ante un bloqueo de alcance no se intenta ejecutar acción.

| Síntoma | Prueba de aula / fuente | Decisión |
|---|---|---|
| Documento de alcance no aprobado | AlcanceTest.test_no_aprobado | Bloquear, obtener aprobación real antes de avanzar. |
| Coincidencia parcial de nombre | AlcanceTest.test_activo | Exigir objeto e identidad exactos; no inferir autorización. |
| Exclusión y permiso entran en conflicto | AlcanceTest.test_exclusion | Exclusión prevalece y se registra inconsistencia. |
| Hora sin zona | AlcanceTest.test_naive | Indeterminado preflight; normalizar a instante UTC con zona, no adivinar. |
| Solicitud al final de ventana | AlcanceTest.test_fin_exclusivo | Semiabierto: rechazar nuevas acciones. |
| Propuesta con base desactualizada | CambiosTest.test_stale | Reconciliar revisión y volver a aprobación. |
| Flujo apunta a nodo ausente | AmenazasTest.test_extremo | Diagrama incompleto; revisar documentación, no descubrir terceros. |
| Control no declarado en flujo | AmenazasTest.test_demo | Candidato documental; verificar implementación antes de confirmar. |
| 100% aprobación con poca cobertura | MatrizTest.test_stale y demo | Separar tasa entre concluyentes, cobertura y pendientes. |
| Caso no aplicable tras ver falla | MatrizTest.test_na_requiere_plan | Exigir decisión de plan previa y conservar observación. |
| Conclusión sin evidencia | MatrizTest.test_evidencia | No admitir pasa/falla; buscar evidencia permitida. |
| Muestra pequeña con cero defectos | MuestreoTest.test_minimo | Definir N, D objetivo, alfa y método; no afirmar defecto cero. |
| Token de fixture incorrecto o 5xx | OraculosTest.test_fixture / test_http_503 | Indeterminado; recuperar fixture, no usar otro destino. |
| 403 con cambio persistente | OraculosTest.test_lateral | Falla del contrato; comprobar efecto independiente limitado. |
| Cuota concurrencia agotada | PresupuestoTest.test_concurrencia | Rechazar reservas, no aumentar límite. |
| Latencia vuelve a normal tras alerta | PresupuestoTest.test_latencia | Parada enclavada; autorización nueva y recuperación. |
| Manifiesto coincide solo parcialmente | EvidenciaTest.test_faltante / test_adicional | Exigir conjunto exacto; conservar manifiesto de referencia. |
| Evidencia alterada | EvidenciaTest.test_modificado | No regenerar esperado para encubrir; investigar procedencia. |
| False se representó como 0 | ConfigTest.test_false_int | Comparar tipo y valor efectivo contra regla. |
| Muchas alertas y bajo valor | TriageTest.test_base_rate | Calcular precisión sobre etiquetas, no sobre alertas crudas. |
| Señales misma condición | TriageTest.test_grupos | Agrupar preservando evidencias, separar build. |
| EPSS viejo | PrioridadTest.test_epss_vencido | Marcar no vigente bajo regla de aula, no tratar como cero universal. |
| Corrección declarada sin retest | FlujoTest.test_inconcluso | Mantener declarado; no borrar evidencia ni cerrar. |
| Retest falla caso legítimo | FlujoTest.test_base | Reabrir por regresión. |
| Aislamiento con ID repetido | DBTest.test_clave_compuesta / test_otro_tenant | Comprobar fila propia y snapshot vecino; no solo rowcount. |
| CSV interpreta fórmulas o corte engaña | ReporteTest.test_formulas / MetricasTest.test_cerrado_futuro | Perfil cerrado, no texto arbitrario; calcular estados al corte. |

Para ejecutar un caso específico, por ejemplo `python3 -B -m unittest discover -s tests -k OraculosTest.test_lateral -v`; consulta D. No cambiar pruebas para hacer pasar resultados. Documentar síntoma, precondición, versión, decisión, evidencia y responsable de siguiente acción.
