# 09 · Diagramas Bow-tie, barreras y árbol de fallos

**Competencia:** distinguir rutas causales, barreras preventivas y mitigadoras, dependencias y supuestos de independencia.

Un Bow-tie sitúa un evento central, antes del cual se describen causas y después posibles consecuencias. Una barrera preventiva reduce probabilidad de que la causa produzca evento; una mitigadora reduce magnitud posterior. Una barrera de detección puede limitar tiempo hasta contención y así impacto. El diagrama no asigna automáticamente probabilidades.

~~~mermaid
flowchart LR
    C1[Error de asignación] --> P1[Validación del tenant]
    C2[Cambio de permiso] --> P2[Revisión y prueba]
    P1 --> E[Documento expuesto a tenant incorrecto]
    P2 --> E
    E --> M1[Registro y respuesta]
    E --> M2[Procedimiento de protección y recuperación]
    M1 --> I1[Duración de exposición]
    M2 --> I2[Consecuencia contractual y operacional]
~~~

Las flechas muestran rutas de riesgo, no instrucciones de ataque. Una barrera puede ser inefectiva por configuración, fallo humano, cobertura incompleta o evento común. Si la autorización y la auditoría consultan la misma tabla incorrecta, no son independientes.

## Lógica de probabilidad

Supón dos barreras independientes necesarias para que un evento se materialice; sus probabilidades de fallo son 0,1 y 0,2. P(ambas fallan) = 0,02. Si cualquiera de dos condiciones basta, P(A o B) = P(A)+P(B)-P(A y B) = 0,28. Con independencia desconocida, el valor 0,02 no puede afirmarse: la intersección queda entre max(0, 0,1+0,2-1)=0 y min(0,1,0,2)=0,1. 

Añade causa común con probabilidad 0,05 que deshabilita ambas barreras; en el resto de casos, falla independiente. P(ambas) = 0,05+0,95×0,02=0,069. La supuesta segunda capa da mucho menos beneficio cuando comparte dependencia. Identifica eventos y probabilidades condicionales en la misma unidad temporal o exposición; no multipliques tasas de eventos de unidades incompatibles.

## Verificación y uso

Para cada barrera escribe propósito, condiciones de demanda, propietario, cómo se prueba, última evidencia y factores de degradación. Un detector sin cobertura del flujo específico no puede acreditarse como barrera de todos los escenarios. Las pruebas del módulo 29 permiten distinguir diseñado vs operativo.

**Práctica:** laboratorio [barreras](laboratorios/L03-barreras.md): compara independencia y causa común. Cambia 0,05 a 0,2 y explica el límite de reducción. Construye un Bow-tie para indisponibilidad de DB y describe una barrera que depende de otra.
