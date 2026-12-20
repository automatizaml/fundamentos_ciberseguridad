# Evaluación del módulo 09

[Índice](README.md) · [Soluciones y rúbrica](soluciones.md)

**100 puntos.** Se recomienda 3–4 horas tras completar las lecciones. Usa hoja de cálculo o Python para verificar, no para sustituir la explicación. Entrega un informe Markdown con resultados, fórmulas, unidades, supuestos, comandos y salidas mínimas. Los valores son ficticios y los modelos no proporcionan seguridad real. No uses secretos ni conectes sistemas externos.

## A. Enteros y aritmética — 25 puntos

1. **Representación (5).** Representa 4660 en dos bytes big endian y little endian; calcula 0x5a XOR 0xc3 y explica por qué el resultado no constituye cifrado.
2. **Potencias (6).** Calcula −17 mod 5 y 7^13 mod 19. Muestra los cuadrados sucesivos y cómo seleccionas los exponentes.
3. **Euclides, inverso y CRT (8).** Calcula MCD(99,78) y coeficientes de Bézout; indica si 78 tiene inverso módulo 99. Calcula el inverso de 7 módulo 26. Resuelve x≡2 (mod 5), x≡3 (mod 7); indica la clase completa de soluciones.
4. **Primalidad (6).** Clasifica 97 y 341 mediante división razonada; comprueba 341 con el criterio de Fermat en base 2. Explica qué demuestra (y qué no) una prueba probable; ¿es lícito usar el programa del módulo para primos auténticos de gran tamaño?

## B. Álgebra y campos — 20 puntos

5. **Grupos (6).** Enumera las unidades módulo 10; calcula orden de 3 y justifica si genera las unidades. Explica por qué el anillo completo no es grupo multiplicativo.
6. **GF(256) (8).** Usa el polinomio AES x⁸+x⁴+x³+x+1. Calcula 0x57·0x83 en GF(256) (muestra al menos una reducción) y compáralo con el producto ordinario módulo 256. Verifica 0x53·0xca=1. Describe qué operación aparece en MixColumns sin implementar AES.
7. **Curva (6).** En y²=x³+2x+2 sobre F17, verifica que G=(5,1) pertenece; calcula 2G mostrando inverso de denominador, pendiente, coordenadas; indica identidad y opuesto de G. Confirma con el programa. ¿Qué riesgo supone extrapolar el cálculo a una curva de producción?

## C. Probabilidad y entropía — 25 puntos

8. **Conteo y Bayes (8).** Una etiqueta ficticia de 8 símbolos elegidos uniformemente e independientemente de un alfabeto de 16 tiene cuántas combinaciones y cuántos bits de información bajo estos supuestos. Un detector tiene prevalencia 1%, sensibilidad 90% y falsos positivos 5%. Calcula P(incidente | alerta), explica la diferencia con sensibilidad.
9. **Entropía (7).** Para pesos (7,1,1,1), calcula Pmax, Shannon y min-entropía. Compara con fuente uniforme de cuatro símbolos. Una secuencia ABAB… tiene histograma balanceado: ¿qué puede inferirse y qué no?
10. **Sesgo (5).** Enumera conteos de los 8 valores equiprobables 0…7 reducidos módulo 6. Calcula probabilidades extremas y min-entropía. Explica el principio de una API uniforme de rango y diferencia de un PRNG de simulación.
11. **Colisiones (5).** Un registro simulado asigna identificadores independientes uniformes de 32 bits. Con 10.000 registros, aproxima la probabilidad de al menos una colisión; explica efecto de duplicar k y por qué no es una medida de resistencia a preimagen.

## D. Integración y evidencia — 30 puntos

12. **Igualdades clásicas (8).** Para el ejemplo público RSA n=55, e=3, d=27, residuo m=7, verifica la identidad y relación de exponentes módulo 40. Con p=23, g=5 y exponentes públicos 6 y 15, calcula los dos valores intermedios y coincidencia. Explica por qué ni identidad ni coincidencia constituyen un cifrado autenticado seguro.
13. **Polinomios y transición postcuántica (8).** En Z17[X]/(X⁴+1), calcula (1+2X)(3+X) y X³·X. Explica la ecuación de aula b=A·s+e, por qué añadir un ruido no convierte automáticamente un esquema en seguro, y la diferencia entre una KEM y el cifrado de documentos.
14. **Informe de asesoría (6).** El portal ficticio de documentos registra identificadores aleatorios de 32 bits para 10.000 objetos por tenant. El desarrollador dice que los valores de 32 bits garantizan unicidad, usa una secuencia PRNG con semilla fija para secretos, propone cifrar archivos empleando el ejemplo de RSA de esta unidad y afirma que cualquier polinomio modular es resistente a ataques cuánticos. Identifica cuatro errores y recomienda controles de diseño verificables sin escribir mecanismos criptográficos propios. Considera unicidad dentro del tenant, separación de objetivos y evidencias, y qué se estudiará en los módulos 10–12.
15. **Reproducibilidad (8).** Ejecuta los doce programas y la suite. Añade al menos dos pruebas originales, una positiva de propiedad y una negativa de dominio, en tu copia local de tests. Explica qué evidencia aportan y qué no demuestran. Entrega el número real de pruebas y estado. Una suite que ejecuta cero casos no es una suite aprobada.

La evaluación no solicita realizar ataques, crear claves utilizables, analizar material ajeno ni cifrar datos reales. El objetivo es razonar matemáticamente y reconocer límites operativos.
