# Soluciones y rúbrica

**1 (8):** 4 por ámbito/revisión/ventana/operación, 2 por prueba negativa y 2 por detención. El instante inicio entra y el final no; revisión ajena deniega aunque la operación esté incluida.

**2 (12):** 4 por descomposición de cada contrato, 4 por comparar datos exactos y efectos, 4 por explicar resultado negativo. R-01: 404, solo error genérico, cero cambios y un evento de denegación conocido. Ejemplo de falla sintética: mismo 404 con cero eventos, dictamen FALLA. R-02: aprobación por revisor legítimo en revisión v2, respuesta 200 con estado aprobado v3, únicamente A/D-1 cambia, evento congruente. No se construye el oráculo usando la propia función de control.

**3 (8):** E=10; cobertura 10/12=83.33%; tasa de aprobación sobre ejecutados 8/10=80%; sobre plan 8/12=66.67%. Otorgar 2 por cada cálculo y 2 por advertir que falla crítica impide candidato aunque el porcentaje sea alto.

**4 (10):** 2 por bytes antes del parser, 2 por UTF-8/NFC, 2 por duplicados, 2 por bool/float/version, 2 por distinguir control de entrada de autorización/SQL/salida. El límite 80 acepta exactamente 80 y 81 se rechaza.

**5 (16):** 4 por tabla de verdad independiente, 4 por la diferencia entre selección parametrizada y ámbito, 4 por clave/FK compuesta y 4 por versión y separación de funciones. En revisión, BETO aprueba, no ANA/CLARA/DANI/ELI. D-1 de A y de B no son la misma fila. CAS no aplica al repetir versión antigua. No declarar RLS verificada.

**6 (14):** 4 por flujo 1→2→3, 4 por 503 y comparación exacta, 3 por evento y 3 por alcance. La excepción FalloAula es deliberada; después del rollback estado y eventos permanecen iguales, no queda transacción abierta, reintento permitido v2 confirma v3. No afirmar recuperación de caída real.

**7 (10):** 4 por dos ensayos reproducidos, 4 por interpretación (clave y autorización fresca; ámbito y versión; saldo y ventana; campos del evento), 2 por límites de concurrencia y alcance. No extrapolar diccionario local como servicio.

**8 (8):** 3 por copia e independencia, 3 por manifiesto y modificación detectada, 2 por límites. integrity_check y foreign_key_check no equivalen a satisfacción de reglas de negocio; SHA-256 no firma, RPO/RTO no se miden.

**9 (14):** 4 por ejecutar y registrar tres demostraciones y 12 contratos de integración, 4 por procedencias y comparabilidad, 4 por compuerta y recuperación, 2 por riesgo residual. Retest PENDIENTE, regresión PASA, restore y monitoreo NO_EJECUTADO, revisión BLOQUEADO; gate PENDIENTE. No se ejecutó baseline de seguridad anterior ni despliegue. El expediente es una demostración reproducible, no liberación efectiva.

Para resultados diferentes, otorgar puntaje por diagnóstico correcto de bloqueo o limitación. No deducir aprobación formal ni cerrar casos reales.
