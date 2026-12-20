# Soluciones comentadas y rúbrica

[Índice](README.md) · [Evaluación](evaluacion.md)

Revisa después de resolver. Acepta razonamientos equivalentes, fracciones exactas o redondeos justificados. Usar Python para comprobar no sustituye la derivación ni explica los límites.

## A. Enteros y aritmética (25)

1. (5) 4660=0x1234: big endian 12 34, little endian 34 12 (2); XOR 0x99 (2); operación reversible y pública, sin mecanismo de seguridad por sí sola (1).
2. (6) −17=−4·5+3: 3 (2). 7²≡11, 7⁴≡7, 7⁸≡11 módulo 19; 13=8+4+1, 11·7·7≡7 (4). No formar primero una potencia grande.
3. (8) 99=78+21; 78=3·21+15; 21=15+6; 15=2·6+3; 6=2·3. Retroceso: 3=−11·99+14·78 (3). No hay inverso de 78 módulo 99 pues MCD=3 (1). 7·15=105≡1 mod 26 (2). x=2+5t; 5t≡1 mod 7; t≡3 mod 7, x≡17 mod 35 (2).
4. (6) Para 97 bastan divisores primos 2,3,5,7 (2); 341=11·31 pero 2³⁴⁰≡1 mod 341 (2). Fermat puede aceptar compuestos; Miller–Rabin tiene garantía acotada según bases y dominio; el código solo considera n<2³² y no genera claves (2).

## B. Álgebra y campos (20)

5. (6) U(10)={1,3,7,9} (2); 3,9,7,1 por potencias sucesivas: orden 4, genera el grupo (2); 0 y 2 por ejemplo no son invertibles y no integran grupo multiplicativo (2).
6. (8) Multiplicar polinomios binarios usando XOR (2). Como 0x83=0x80+0x02+0x01, sucesivos productos por x de 0x57 son ae, 47 (reducción por 0x1b), 8e, 07, 0e, 1c, 38; XOR de 38,ae,57 es c1 (3). Producto entero módulo 256=0x85 (1). 0x53·0xca=1 en el campo (1). MixColumns usa combinaciones lineales de bytes en el campo, no producto entero (1).
7. (6) 1²≡5³+2·5+2=137≡1 (1). Pendiente (3·25+2)/(2·1)≡9·9≡13, pues 2⁻¹≡9; x=13²−10≡6, y=13(5−6)−1≡3 (2). O=identidad, −G=(5,16) (1). Comprobar resultado (1); curva pequeña, tiempos y validación no adecuados a producción (1).

## C. Probabilidad y entropía (25)

8. (8) 16⁸=2³²=4.294.967.296; 32 bits bajo uniforme e independencia (3). Bayes: 0,01·0,90/(0,01·0,90+0,99·0,05)=2/13≈15,38% (3). La sensibilidad condiciona por incidente; el valor predictivo condiciona por alerta; los falsos positivos dominan cuando el evento es raro (2).
9. (7) Pmax=0,7 (1); H=−0,7 log₂(0,7)−3·0,1 log₂(0,1)≈1,35678 bits (2); Hmin=−log₂(0,7)≈0,51457 bits (2). Uniforme: H=Hmin=2 (1). Histograma no demuestra independencia; patrón alternante predecible una vez conocida la fase (1).
10. (5) Conteos (2,2,1,1,1,1), probabilidades (1/4,1/4,1/8,1/8,1/8,1/8) (2); Hmin=2 bits (1); una API segura uniforme evita favorecer residuos; RNG de simulación no ofrece la impredecibilidad requerida para secretos (2).
11. (5) N=2³², λ=k(k−1)/(2N)=aprox. 0,011640368 (2); P≈1−exp(−λ)=0,01157288≈1,1573% (1). Duplicar k casi cuadruplica λ, no exactamente P cuando crece (1). Es probabilidad de repetición entre pares, no dificultad de encontrar una entrada para una salida dada (1).

## D. Integración y evidencia (30)

12. (8) φ(55)=40, 3·27=81≡1 mod 40; 7³ mod 55=13, 13²⁷ mod 55=7 (3). 5⁶ mod 23=8, 5¹⁵ mod 23=19, 19⁶ mod 23=8¹⁵ mod 23=2 (3). Parámetros públicos mínimos, sin esquema de padding, autenticación, KDF ni seguridad de implementación; coincidencia no acredita una identidad (2).
13. (8) Producto =3+7X+2X² (2); X⁴≡−1≡16 (2). Los errores pequeños cambian las ecuaciones; la dificultad depende de distribución, estructura, dimensiones y parámetros analizados, no del mero añadido de ruido (2). Una KEM encapsula/decapsula un secreto compartido mediante mecanismos definidos; archivos requieren construcción autenticada de cifrado y gestión de claves apropiadas (2).
14. (6) Unicidad no garantizada: aprox. 1,16% de al menos una colisión para un conjunto de 10.000 en un tenant bajo hipótesis uniformes; usar unicidad compuesta (tenant_id, identificador), generación apropiada y reintentos acotados de asignación (1,5). Semilla fija reproduce, no es fuente para secretos; usar APIs criptográficas adecuadas, no registrar secretos (1,5). RSA de juguete inválido para protección; adoptar bibliotecas/esquemas estándar y separar integridad, confidencialidad, autenticación y autorización; comprobar controles (1,5). Polinomios no implican PQ; normas, parámetros y análisis, inventario de algoritmos y plan de transición (1,5). Aceptar alternativas razonadas.
15. (8) Evidencia reproducible con versión y resultados de 12 programas (2), suite base 125 casos (2), dos casos nuevos con expectativa justificada y resultados reales (3), distinguir pruebas de corrección de garantías de seguridad e indicar límites (1). Si no dispone del mismo intérprete, registrar la diferencia y el resultado observado.

## Interpretación

- 85–100: comprensión sólida; reforzar los errores puntuales.
- 70–84: comprensión suficiente, revisar los supuestos no justificados.
- Menos de 70: repetir los laboratorios donde falló el razonamiento y las funciones básicas.

Umbrales orientativos, no acreditación formal. Un resultado correcto sin explicación de límites puede perder los puntos de interpretación. El objetivo final es que el estudiante reconozca una construcción matemática correcta y, separadamente, un sistema criptográfico adecuado a su entorno.
