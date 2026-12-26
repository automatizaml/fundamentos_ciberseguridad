# F. Ocho talleres longitudinales

Cada taller integra varios laboratorios; estima entre 90 y 180 minutos de trabajo independiente, según experiencia. Predecir primero, guardar evidencia de aula después. No calificar por que un comando sale 0, sino por interpretar lo probado y lo que falta.

| Taller | Contexto y tarea | Entregable y criterio |
|---|---|---|
| 1. Mesa de respuesta | Labs 01–06; evento de acceso denegado, visibilidad incompleta. Crear caso P2, asignar dueño, comprobar versión, aprobación y dependencias. | Expediente con 3 hechos/referencias, 2 unknowns y decisión HOLD razonada; negativa de autoaprobación. |
| 2. Evidencia | Labs 07–11. Construir manifiesto, copiar bytes propios, registrar custodia y parsear imagen cerrada. | Hash antes/después, prueba truncamiento y cambio, explicar por qué no prueba autenticidad o adquisición física. |
| 3. Cronología | Labs 12–18. Proyectar eventos con binding, distinguir duplicado/conflicto y asociar por ventana; comparar formatos inventados. | Tabla ordenada en UTC, incertidumbre, referencias, dos casos rechazados y privacidad. |
| 4. Hipótesis y alcance | Labs 19–21. Contrastar hipótesis de acceso denegado y de pérdida, calcular RPO/RTO y continuidad. | Matriz de evidencia/contradicción/unknown, última posición recuperable, pérdida y escalamiento. |
| 5. Recuperar | Labs 22–25 y 32–33. Restaurar SQLite memoria y disco, replay con rollback, archive propio y conciliación tenant. | Verificaciones exactas, 3 vs 2 filas, archivo hash, resultado de negativos y HOLD. |
| 6. Comunicación y cierre | Labs 26–30. Gate, métrica, informe, ledger y retest. | Borrador minimizado y no enviado, cronograma interno, acción sin retest pendiente, criterios de aceptación. |
| 7. Arquitectura para SaaS | Lecciones 39–41 y anexos L/M/O. Diseñar recuperación de Firmatraza, Deepquery y Odoo/Softland; no desplegar. | Matriz DB/objetos/ACL/identidad, gotchas de SMTP/agents y prueba negativa por tenant; estimación RTO con supuestos. |
| 8. Simulación integradora | Lab 31 y matriz E. Balancear 9 entradas, clasificar evento, calcular qué se puede recuperar y redactar informe final ficticio. | 5+1+1+2=9, asociación 1, evidencia insuficiente, restore SQLite correcto pero HOLD; registrar 38 pendientes y backlog. |

## Evaluación transversal
Cada entregable debe ser reproducible desde fixtures, conservar referencia, explicitar supuesto/limitación, no incluir datos reales y justificar detención. El alumno puede proponer ensayos de staging sin ejecutarlos. No realizar ataques, respuesta activa, adquisición de memoria/disco de equipos ni comunicación externa como requisito.
