# F — Recetas para razonar y diagnosticar errores matemáticos

[Índice](../README.md) · [A](A-enteros-modular.md) · [B](B-primos-campos.md) · [C](C-probabilidad-entropia.md) · [D](D-curvas-polinomios.md)

Estas recetas se aplican a pruebas matemáticas o artefactos sintéticos propios. Nunca intentar recuperar claves o credenciales reales, suplantar firmas, modificar archivos de producción ni probar servicios externos. Los resultados no certifican mecanismos criptográficos.

| Nº | Síntoma | Evidencia y comprobación | Interpretación / decisión |
|---:|---|---|---|
| 1 | Dos componentes interpretan bytes distintos | Contrato ancho/endianness, hex ficticio 1234/3412, round trip | Identificar codificación; no truncar o canonicalizar arbitrariamente datos ya firmados |
| 2 | Resto negativo difiere entre lenguajes | División euclídea -7=−2·5+3, modulo positivo | Establecer representante canónico; revisar semántica del operador |
| 3 | Inverso «no existe» | MCD y Bézout en ejemplo 6,15 | La ausencia es matemática, no error de biblioteca; no dividir por float |
| 4 | Exponenciación tarda/memoria excesiva en juguete | Comparar residuos intermedios y pow(a,e,m) | No construir potencia entera gigante; no usar código de aula para exponentes secretos |
| 5 | Fermat da primo para 341 | Verificar que pasa base2 y es compuesto por división | Condición necesaria; prueba apropiada y dominio; no generar claves |
| 6 | Producto en AES matemático no coincide mod256 | GF(2^8) 0x80·2=0x1b vs mod256 cero | Confusión de estructura; XOR/reducción polinómica, no implementación AES |
| 7 | Histograma uniforme «demuestra» seguridad RNG | ABABABAB, H marginal=1 | Dependencia/estado/entropía condicional y evaluación formal; no certificar fuente |
| 8 | Un residuo aleatorio aparece más a menudo | Enumerar 8→6, aceptación L=6 | Sesgo modular, API apropiada de rango; no usar random para secretos |
| 9 | Identificadores repetidos en simulación | Universo/muestras, exacta y aproximada cumpleaños | Colisiones naturales vs requisito de unicidad; no interpretar como ataque automático |
| 10 | Resultado de probabilidad cero para evento raro | Comparar 1-exp(-λ) y -expm1(-λ) | Cancelación numérica, no probabilidad matemática cero |
| 11 | ECC pequeño devuelve infinito | Revisar identidad, inversos, escalar múltiplo de orden | O puede ser resultado matemático válido; validación de protocolo es otra cosa |
| 12 | Coeficientes de polinomio de signo distinto | Cociente X^4+1, −1 mod17=16 | Reducción negacíclica, insistir en estructura; no inferir ML-KEM real |

## Plantilla de evidencia

1. Define dominio (entero, campo, grupo, anillo, distribución), conjunto y módulo/longitud.
2. Fija supuestos (independencia, uniformidad, orden, representación, parámetros públicos).
3. Calcula a mano un caso y usa la expresión/programa de verificación; guarda solo salidas sintéticas.
4. Agrega caso frontera y caso negativo; indica excepción esperada o diferencia matemática.
5. Especifica qué **no** prueba: seguridad criptográfica, propiedades de timing, calidad de aleatoriedad de un dispositivo, datos de producción.
6. Documenta versión y fuente normalizada antes de pasar a una biblioteca real en módulos siguientes.

No transformar un ejercicio en una implementación de producción. Ante una discrepancia de datos de servicio reales, escalar al propietario con evidencia redactada y usar bibliotecas/protocolos aprobados, nunca probar secretos contra código de juguete.
