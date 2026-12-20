# 9.7 — Información, entropía de Shannon y min-entropía

[Índice](README.md) · [Anterior](06-combinatoria-probabilidad.md) · [Siguiente](08-aleatoriedad.md)

**Objetivos:** calcular incertidumbre media y probabilidad del resultado más probable, analizar sesgo y dependencia, distinguir longitud y entropía real.

## Información y distribución

Para variable aleatoria discreta X con probabilidades p_i, información de evento de probabilidad p_i>0 es $-\log_2 p_i$. Un evento raro sorprende más; uno seguro aporta 0 información. La entropía de Shannon promedia esa información:

$$H(X)=-\sum_{i:p_i>0}p_i\log_2 p_i.$$

Convención $0\log 0=0$ por límite. No significa que cada realización «contenga» exactamente H bits: es una medida de la distribución. Para N resultados equiprobables, H=log₂ N. Es máxima en uniforme y mínima 0 en determinista. Cambiar representación (hex, base64) no cambia entropía si transformación es biyectiva sobre soporte conocido. Comprimir datos puede acortar longitud esperada, no crea incertidumbre de fuente.

## Min-entropía

En criptografía interesa especialmente el resultado que un adversario puede predecir con mayor probabilidad (en el modelo de distribución y conocimiento especificado). Min-entropía no condicionada:

$$H_\infty(X)=-\log_2\max_i p_i.$$

Si el resultado más probable ocurre con pmax, una predicción óptima de **un** intento tiene éxito pmax. H∞≤H≤log₂ N. Para 4 equiprobables: pmax=1/4, H=H∞=2. Para pesos (7,1,1,1) normalizados a (0,7;0,1;0,1;0,1):
 
| Resultado | p | −log₂ p | contribución p·información |
|---|---:|---:|---:|
| A | 0,7 | 0,5146 | 0,3602 |
| B | 0,1 | 3,3219 | 0,3322 |
| C | 0,1 | 3,3219 | 0,3322 |
| D | 0,1 | 3,3219 | 0,3322 |

H≈1,35678 bits y H∞≈0,51457 bits. Cuatro resultados caben en 2 bits de representación, pero no proporcionan dos bits de incertidumbre bajo esa distribución. Un valor de 0,5146 bits no implica que un token tenga longitud física fraccionaria ni que un atacante tarde medio intento. Expresa pmax. Para distribución determinista, ambas entropías 0 aunque escribamos 256 bits de ceros.

## Dependencia y conocimiento lateral

Shannon cumple $H(X,Y)=H(X)+H(Y\mid X)$. Si X,Y independientes, suma de entropías; si Y=X, entropía conjunta igual a H(X), no dos veces. Min-entropía de variables independientes se suma porque pmax conjunta es producto de máximos. La noción condicional de min-entropía necesita definir qué información y promedio/peor caso se modela; no restar números de manera informal. Un adversario con acceso a un estado, hora predecible, proceso sembrado de nuevo o parte de la salida puede conocer más que el observador.

Ejemplo: alternancia determinista ABABABAB tiene histograma 4 A y 4 B; estimador empírico marginal entrega H=1 bit, pero próximo valor es predecible una vez conocida fase. Si fase misma es aleatoria y secreta, secuencia completa solo tiene como máximo un bit de incertidumbre sobre fase. Las frecuencias equilibradas no prueban independencia, impredecibilidad, ni min-entropía condicional. Un generador de salida pseudorandom puede producir muchos bits de apariencia uniforme a partir de semilla de tamaño limitado. No hay creación ilimitada de entropía informacional por función determinista; seguridad computacional del DRBG es otro concepto.

## Estimación empírica y límites

[entropia.py](codigo/entropia.py) toma pesos enteros y los normaliza a Fraction; emplea log2 en float para medidas. También estima distribuciones marginales por conteo de octetos de muestra sintética. 8 bytes alternos producen H=H∞=1 según histograma. No es evaluación de fuentes de entropía, no aplica métodos IID/no-IID de SP 800-90B, intervalos, estimadores aprobados, tratamiento de dependencia ni pruebas de salud. Ni un millón de observaciones equilibradas demuestra seguridad total. No recoja muestras de claves, tokens ni contraseñas reales.

NIST SP 800-90B aborda fuentes de entropía, evaluación y health tests; 90A describe DRBG y 90C construcciones de RBG. Un informe serio requiere modelo del origen de ruido, estimación conservadora y contexto de uso, no solo aplicar Shannon a archivo. La palabra «entropía de contraseña» a menudo usa supuesto de elección uniforme, inválido para preferencias humanas. En un sistema real se necesita un modelo de selección; no deducir dicha entropía observando longitud o alfabeto.

**Consolidación:** para (1,1,2) calcula pmax, H y H∞; compara con distribución de cuatro equiprobables; explica por qué una secuencia 0101 puede superar prueba superficial de frecuencia. **Práctica:** [09-G](laboratorios/09G-entropia.md). **Fuentes:** R118, R119, R120.
