# F — Recetas de diagnóstico y gestión

[Volver al módulo](../README.md)

Todas las recetas se reproducen con fixtures aislados, no se usan servicios ni datos externos. Antes de tomar una decisión real, revisar evidencia autorizada, fuente, versión y alcance.

| Síntoma | Diagnóstico / pregunta | Práctica | Decisión prudente |
|---|---|---|---|
| Parser acepta mensaje truncado | ¿Valida longitud exacta? | A: T=4, H=2, L=3 | Exigir frontera |
| Límite máximo | ¿Valida tamaño y desplazamiento? | A: 32 vs 33 | Probar contrato, no corrupción |
| Usuario mismo dueño en otro tenant | ¿Se verifica pertenencia? | B: fila D3 | Denegar según política |
| Rol de equipo | ¿Existe alcance cruzado explícito? | B: T1/T2 | Mantener aislamiento |
| ID reservado | ¿Hay registro publicado? | C: estado | No asignar score |
| ID rechazado | ¿Sustitución o error? | C: estado | Revisar historial |
| Fuentes en conflicto | ¿Misma revisión/autoridad? | C, M | Registrar conflicto |
| 1.10 vs 1.9 | ¿Orden numérico correcto? | D: cmp | Comparador de ecosistema |
| Build metadata distinta | ¿Misma precedencia o binario igual? | D: +a/+b | Conservar identidad |
| Rango extremo | ¿Inclusivo/exclusivo? | D: fin | Aplicar contrato |
| Backport distro | ¿Aviso por release y revisión? | E: 1ubuntu1 / 1ubuntu2 | No concluir por upstream |
| Epoch mayor | ¿Qué precedencia define dpkg? | E: par 2 | No comparar como SemVer |
| Versión instalada no activa | ¿Runtime usa build nuevo? | F/O: comparación | Verificar instancia |
| SBOM parcial | ¿Existe cobertura completa? | F: None | No inferir ausencia |
| Versiones iguales | ¿Digest y build coinciden? | F: hash simbólico | Mantener evidencia |
| Función opcional | ¿Configuración efectiva conocida? | G: tres estados | Indeterminado si falta |
| No coincide paquete | ¿Identidad completa? | G | Descartar combinación, no activo |
| VEX no afectado | ¿Justificación y emisor? | H | Revisar |
| VEX anterior al rebuild | ¿Mismo build? | H | No transferir decisión |
| Score sin vector | ¿Métricas y versión? | I | Requerir procedencia |
| CVSS 3.1 redondeo | ¿Techo a décima? | I: 4.02 | Evitar round convencional |
| Score ambiental cambia | ¿Requisitos/métricas modificadas? | I | Registrar justificación |
| 4.0 MacroVector | ¿Se calculó score oficial? | J: None | No inferir desde número de clase |
| E:X | ¿Default no definido vs señal real? | J | Distinguir hipótesis |
| EPSS bajo | ¿Evento global o riesgo local? | K: umbrales | No descartar |
| Precision sin seleccionados | ¿Denominador cero? | K: threshold 1 | None |
| KEV ausente | ¿Snapshot completo y fresco? | L | No inferir falta de explotación |
| Duplicados | ¿Mismo activo/build/componente/aviso? | M | Agrupar sin borrar fuentes |
| CVSS medio + KEV | ¿Prioridad depende de señales? | N/Q | P1 bajo política de aula |
| Datos faltantes | ¿Cuál estado indeterminado? | N | Validar, no rebajar |
| Parche aplicado sin runtime | ¿Retest comparable? | O | Pendiente |
| 100% de cierres puntuales | ¿Vencidos y sin ficha? | P | Informar denominadores |
| Caso integrado sin score | ¿Falta afectación o severidad? | Q | Mantener null |
