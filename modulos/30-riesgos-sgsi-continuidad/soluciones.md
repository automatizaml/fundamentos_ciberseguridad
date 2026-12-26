# Soluciones orientativas

Para preguntas abiertas se evalúa coherencia, trazabilidad y límites, no coincidencia literal. Consulta [integrador](fixtures/integrador-resultado.json), no copies cifras sin derivación. 

1. Vulnerabilidad: debilidad; exposición: condición relevante; incidente: hecho; riesgo: escenario incierto y efectos. Ejemplo: error de asociación permite acceso al documento de otro tenant, afecta confidencialidad e integridad. Hallazgo de fixture no es incidente real.
2. Separación: ningún acceso indebido permitido, prueba crítica requerida. Límite P(L>20 M)≤.05 anual bajo modelo aprobado, fecha/criterio; dueño y dirección competentes; UNKNOWN/HOLD. Cero tolerancia operativa no afirma p matemática cero.
3. Contrafactual documentado sin controles específicos, actual con controles/evidencia, objetivo tras tratamiento. Actual se reevalúa cuando hay evidencia y cambios, no por promesa.
4. 0,009×100 M=.9 M; .49×2 M=.98 M. Valores similares pero el primer escenario expone a pérdida de 100 M, segundo a 2 M. No sumar/reinterpretar matriz ordinal.
5. .05+.95×.1×.2=.069. Causa común deshabilita ambos, fuera de ella fallos independientes. Sin esta hipótesis no multiplicar directamente.
6. 1−exp(−.6)=.45119; 1−.8^(1/4)≈.05426. Poisson constante, unidad año.
7. −ln(.05)/(3×.5)≈1.997 eventos/año. Si detección desconocida no se identifica λ; se requieren datos o rangos.
8. μ=9 M; Var(X)=15.5 M²; ALE=5.4 M/año; Var(L)=.6(15.5+81)=57.9 M² del total anual. CLP² al usar unidades monetarias base.
9. VaR=3, masa cola=1.5, ES=(10+.5×3)/1.5=7.6667, excedencia 1/5=.2. >=3 tiene masa .4, no .3.
10. Independientes P(ambos)=.01, causa común total=.1. Media ambas 2 M. Misma marginal, cola distinta; [L13](laboratorios/L13-dependencia.md).
11. .36×6.3 M=2.268 M; reducción 3.132 M; beneficio neto 2.132 M/año. VAN −3+2.132/(1.1)+2.132/(1.1²)+2.132/(1.1³)≈2.302 M. HOLD si restricción crítica no satisfecha, no permiso por VAN.
12. BIA impactos temporales; RTO tiempo objetivo para nivel definido; RPO retroceso coherente; MTPD intolerancia; MBCO nivel mínimo. 150 min y 10 min, con evidencia ausente UNKNOWN aunque cifras encajen.
13. Red→DB→API→validación 3.5h, serial 6h. DB a 1h termina 1.5; objetos 2h dominante, fin 3h; ruta red→objetos→API→validación. Asumir recursos paralelos.
14. B=400, excedente 20/h, 20h. Para limpiar 4 h: 100+400/4=200/h. A 90/h crece 10/h, no limpia.
15. Integridad motor, referencias/hashes coherentes, autorización/flujo positivo y negativo, RTO/RPO/capacidad; no autorizar si crítico no pasa; reparar/reconciliar, repetir prueba. [L26](laboratorios/L26-restore.md).
16. Tabletop decisiones, restore mecanismo de recuperación, integral proceso/equipos; declarar ausencia suplente y medir activación. Comunicación: «portal no disponible; punto de datos en verificación; próxima actualización T+…».
17. 27001 requisitos del SGSI; 27002 orientación controles; 27005 guía riesgo; 22301 requisitos continuidad; CSF resultados de ciberseguridad. No se reproduce norma, no prueba conformidad, certificación, seguridad real ni cumplimiento jurídico.
18. R01 separación → C01 autorización → prueba positiva/negativa. Incluir control necesario, justificar razón, estado y evidencia; exclusión razonada y comparación referencia completa privilegiada/autorizada. Controles adicionales posibles. No usar IDs locales como ISO.
19. 10/100=10% cobertura, 8/100=8% de aplicables, 8/10=80% concluyentes. No representa seguridad del sistema; 90 pendientes.
20. HOLD; evidencia del criterio de servicio/alcance/versiones, responsabilidad, contrato/salida, vigencia y prueba; score no compensa requisito obligatorio.
21. Causa runbook/inventario omite objetos; corrección recuperar fixture, acción revisar inventario y prueba coherencia, formar suplente y retest. Auditoría compara criterios y evidencia de forma independiente; dirección decide recursos/acciones.
22. Aplicar rúbrica; integrador actual produce HOLD con criterios no concluyentes, proveedor desconocido, SoA incompleta, continuidad no demostrada y excedencia de modelo. Hipótesis y pendientes forman parte del resultado, no son errores que se oculten.

**Advertencia:** ninguno de los valores es recomendación financiera o límite operativo real. Requieren evaluación y autoridad de contexto. 
