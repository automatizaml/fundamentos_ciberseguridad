# 9.9 — Paradoja del cumpleaños, colisiones y fuerza criptográfica

[Índice](README.md) · [Anterior](08-aleatoriedad.md) · [Siguiente](10-puente-rsa-dh.md)

**Objetivos:** derivar probabilidad de colisión, distinguir preimagen y colisión, calcular órdenes de magnitud y reconocer límites clásicos y cuánticos.

## Preimagen y colisión

Para función ideal con salidas de b bits, hay N=2^b valores. Una preimagen de y es entrada x con f(x)=y; segunda preimagen exige encontrar otra entrada distinta para una dada; colisión exige encontrar cualquier par de entradas distintas con la misma salida. No son la misma pregunta. El principio del palomar garantiza que una función de dominio mayor al codominio tiene colisiones, pero no dice que sea eficiente encontrarlas. Un hash criptográfico no es inyectivo sobre todos los mensajes; se requiere resistencia computacional a propiedades pertinentes. Un checksum corto para detectar errores accidentales no ofrece resistencia criptográfica por definición.

Bajo modelo idealizado de salidas independientes uniformes, probabilidad de que un primer valor coincida con otro es 1/N; para que algún par de k valores coincida hay k(k−1)/2 pares potenciales. No sumar probabilidades de pares como si fueran disjuntos: la suma proporciona cota de unión, mientras la probabilidad exacta usa complemento.

## Derivación exacta

Para k muestras independientes con reemplazo sobre N resultados:
 
$$P(\text{ninguna colisión}) = \prod_{i=0}^{k-1}\left(1-\frac{i}{N}\right),\quad 0\le k\le N.$$

Al llegar al i-ésimo valor condicionado a que los anteriores son distintos, existen i ocupados, N−i libres. El primer factor es 1. Entonces $P(\text{colisión})=1-P(\text{ninguna})$; k>N implica 1. Para N=8,k=2 es 1/8; k=3, no colisión 1·7/8·6/8=42/64, colisión=22/64=11/32.

En cumpleaños, suponiendo 365 días uniformes e independientes y sin bisiestos, 23 personas producen probabilidad ≈0,5073 de alguna coincidencia, no de coincidencia con un día específico. En práctica nacimientos pueden no uniformes/independientes: el ejemplo enseña matemática, no demografía. Exacta implementa Fraction con N≤1e6 y k≤1000 por tamaño de numeradores/denominadores.

## Aproximación

Usando ln(1−x)≈−x para x pequeño y suma 0+...+(k−1)=k(k−1)/2:
 
$$P(\text{colisión})\approx1-\exp\left(-\frac{k(k-1)}{2N}\right).$$

Válida especialmente cuando k pequeño respecto de N y términos de orden superior no dominan; cerca de saturación o k comparable al universo la aproximación puede ser poco informativa. Para prob≈1/2, k≈√(2N ln2)≈1,1774√N (si N grande). Este es origen de costo genérico de colisión del orden $2^{b/2}$ para salida b bits en modelo ideal. No equivale a romper firmas o obtener preimagen por costo igual: objetivo, implementación y algoritmo específicos importan. No implementar búsquedas de colisiones sobre hashes reales en este laboratorio: solo se calculan probabilidades.

| Espacio uniforme | Muestras k | Probabilidad aproximada |
|---|---:|---:|
| 2^32 | 10.000 | 0,0115729 ≈1,16% |
| 2^64 | 1.000.000 | 2,7105×10^-8 |
| 2^128 | 1.000.000 | ≈1,4694×10^-27 |

Usar -expm1(-λ) evita pérdida de precisión de 1-exp(-λ) para λ pequeño. [colisiones.py](codigo/colisiones.py) calcula exacta en universo pequeño y aproximada con bits≤512, k acotado. No genera muestras de hash, no certifica función ni predice fallas reales.

## Fuerza y riesgo

Bits de salida, bits de clave, entropía y fuerza estimada son magnitudes distintas. Clave uniforme de n bits tiene espacio 2^n; fuerza puede ser menor debido a ataques matemáticos, modo de operación, truncado, protocolos, implementación o fuentes. Las tablas de NIST para equivalencias entre familias distinguen parámetros (RSA módulo, curva orden, simétrico bits), no se comparan directamente 2048 RSA y 256 AES por longitud. Consultar SP 800-57/estándares vigentes en un diseño real. Riesgo de colisiones de nonce depende de número de mensajes por clave, no solo total de sistema (pueden existir dependencia o distribución no uniforme).

En computación cuántica, Grover da aceleración cuadrática ideal en búsqueda no estructurada; no significa dividir por dos bits de **todo** algoritmo sin modelar oracle, puertas, memoria, paralelismo y corrección de errores. Shor afecta problemas de factorización y logaritmo discreto en un modelo cuántico adecuado de gran escala. No extrapolar estos resultados a ruptura de todo cifrado, ni afirmar plazos. Módulo 12 profundiza transición y gestión de riesgos; 9.12 introducirá problema algebraico alternativo.

**Consolidación:** calcula P exacta para N=16,k=3; aproxima para b=32,k=1000; explica diferencia entre colisión y preimagen y por qué exponente de seguridad no es directamente longitud de representación. **Práctica:** [09-I](laboratorios/09I-colisiones.md). **Fuentes:** R112, R123, R124, R125.
