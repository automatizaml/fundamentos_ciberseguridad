# Módulo 09 — Fundamentos matemáticos de la criptografía

[Programa](../../docs/programa.md) · [Anterior: módulo 08](../08-controles-red/README.md) · [Inicio](../../README.md)

**Parte III: Criptografía · Nivel intermedio a avanzado · Dedicación estimada: 40–48 horas (no pilotada).**

Esta unidad construye el puente entre los números que manipula un programa y las propiedades que requiere la protección de información. Aprenderemos a justificar los cálculos, comprobar sus propiedades con código, distinguir probabilidad de certeza y reconocer los supuestos que limitan un argumento criptográfico. El objetivo no es implementar una biblioteca de seguridad: es poder comprender, seleccionar y usar correctamente mecanismos normalizados en las siguientes unidades.

**Requisitos:** módulos 01–08, programación Python básica, álgebra escolar y capacidad de ejecutar pruebas. Se introducen desde cero las congruencias, estructuras algebraicas y medidas de información necesarias. Python 3.12, biblioteca estándar; sin dependencias de terceros.

## Resultados de aprendizaje

Al completar este módulo podrás:

- Interpretar bytes, bits, orden de bytes, XOR, aritmética de ancho fijo y complejidad.
- Calcular congruencias, potencias, MCD, coeficientes de Bézout, inversos y sistemas CRT, justificando cuándo existen.
- Distinguir primalidad de factorización y comprender las garantías de Miller–Rabin.
- Identificar grupos, anillos, campos, órdenes y subgrupos; operar en GF(2^8) como preparación para AES.
- Calcular espacios, probabilidades condicionales, independencia, entropía de Shannon y min-entropía.
- Analizar sesgos, dependencias, colisiones y requisitos diferentes de clave, nonce y salt.
- Explicar las igualdades algebraicas que subyacen a RSA y Diffie–Hellman, y los límites de esas igualdades.
- Calcular sumas de puntos, multiplicación escalar y productos polinómicos en modelos pequeños; comprender la intuición de aprendizaje con errores que motiva ML-KEM.
- Repetir cálculos, evaluar pruebas, identificar incertidumbres y documentar por qué un ejemplo matemático no constituye criptografía segura.

## Lecciones

| Lección | Núcleo |
|---|---|
| [9.1](01-bits-y-modelos.md) | Bits, representaciones, objetivos y modelos de seguridad |
| [9.2](02-aritmetica-modular.md) | Congruencias, exponenciación por cuadrados |
| [9.3](03-euclides-crt.md) | Euclides, Bézout, inversos, CRT |
| [9.4](04-primos.md) | Primalidad, Fermat, Miller–Rabin y factorización |
| [9.5](05-grupos-y-campos.md) | Álgebra abstracta aplicada, campos finitos, GF(256) |
| [9.6](06-combinatoria-probabilidad.md) | Combinatoria, binomial, Bayes |
| [9.7](07-entropia.md) | Entropía de Shannon, min-entropía, dependencia |
| [9.8](08-aleatoriedad.md) | PRNG, CSPRNG, aleatoriedad y sesgo |
| [9.9](09-colisiones.md) | Colisiones, preimagen y fuerza criptográfica |
| [9.10](10-puente-rsa-dh.md) | Identidades RSA y Diffie–Hellman de juguete |
| [9.11](11-curvas-elipticas.md) | Curvas elípticas y grupos de puntos |
| [9.12](12-postcuantica.md) | Retículos, ecuaciones ruidosas y puente a ML-KEM |

## Laboratorios y programas

| Laboratorio | Código |
|---|---|
| [09-A — Bits y palabras](laboratorios/09A-bits.md) | [bits.py](codigo/bits.py) |
| [09-B — Congruencias](laboratorios/09B-modular.md) | [modular.py](codigo/modular.py) |
| [09-C — Bézout y CRT](laboratorios/09C-euclides.md) | [modular.py](codigo/modular.py) |
| [09-D — Primalidad acotada](laboratorios/09D-primos.md) | [primos.py](codigo/primos.py) |
| [09-E — Estructuras algebraicas](laboratorios/09E-algebra.md) | [grupos.py](codigo/grupos.py), [gf256.py](codigo/gf256.py) |
| [09-F — Probabilidad exacta](laboratorios/09F-probabilidad.md) | [probabilidad.py](codigo/probabilidad.py) |
| [09-G — Entropía y dependencia](laboratorios/09G-entropia.md) | [entropia.py](codigo/entropia.py) |
| [09-H — Aleatoriedad y sesgo](laboratorios/09H-azar.md) | [azar.py](codigo/azar.py) |
| [09-I — Colisiones](laboratorios/09I-colisiones.md) | [colisiones.py](codigo/colisiones.py) |
| [09-J — Identidades clásicas](laboratorios/09J-clasico.md) | [puente_clasico.py](codigo/puente_clasico.py) |
| [09-K — Curva elíptica pequeña](laboratorios/09K-curva.md) | [curva.py](codigo/curva.py) |
| [09-L — Polinomios y ruido](laboratorios/09L-polinomios.md) | [polinomios.py](codigo/polinomios.py) |

Desde esta carpeta:
```bash
python3 -B codigo/bits.py
python3 -B codigo/modular.py
python3 -B codigo/primos.py
python3 -B codigo/grupos.py
python3 -B codigo/gf256.py
python3 -B codigo/probabilidad.py
python3 -B codigo/entropia.py
python3 -B codigo/azar.py
python3 -B codigo/colisiones.py
python3 -B codigo/puente_clasico.py
python3 -B codigo/curva.py
python3 -B codigo/polinomios.py
python3 -B -m unittest discover -s tests -v
```

Consigna: calcula a mano antes de ejecutar, compara salida con hipótesis, explica desacuerdo y documenta una prueba adicional. Las funciones están deliberadamente acotadas y no implementan seguridad de tiempo constante. No usar datos reales, secretos, claves, contraseñas ni cifrado de producción. No hay tráfico de red; una demostración de API de azar del SO produce solamente longitud y comprobación de rango, sin mostrar ni almacenar valores aleatorios. RSA, DH, ECC y anillo polinómico son modelos con parámetros públicos diminutos; no implementaciones utilizables.

## Catálogos y recetas

429 ejemplos entre 387 expresiones matemáticas evaluadas y 42 filas de comandos (incluyen equivalencias de plataforma):

- [A — Enteros, bits, módulo y Euclides](anexos/A-enteros-modular.md): 103.
- [B — Primos, grupos y campos finitos](anexos/B-primos-campos.md): 89.
- [C — Probabilidad, entropía y azar](anexos/C-probabilidad-entropia.md): 111.
- [D — Curvas y polinomios](anexos/D-curvas-polinomios.md): 84.
- [E — Comandos de ejecución, pruebas y consulta](anexos/E-comandos.md): 42.
- [F — Recetas de diagnóstico matemático](anexos/F-recetas.md): 12.

## Caso transversal

La empresa ficticia del curso quiere proteger documentos y controlar accesos a un portal multiempresa. Su asesor debe interpretar requisitos de integridad, confidencialidad, autenticidad, fuerza criptográfica y unicidad de identificadores, y explicar por qué ni el tamaño de un campo de base de datos ni el éxito de un modelo de juguete prueban seguridad. La evaluación exige una decisión justificada, cálculo y pruebas reproducibles; no el diseño de un cifrado propio.

## Evaluación y calidad

[Evaluación (100 puntos)](evaluacion.md) · [Soluciones y rúbrica](soluciones.md) · [Glosario](glosario.md) · [Registro de pruebas](registro-pruebas.md) · [Referencias R112–R129](../../docs/referencias.md).

Verificados doce programas, los bloques Python de los doce laboratorios y 125 pruebas automatizadas. Las 387 expresiones de A–D fueron evaluadas; 39 comandos de E se ejecutaron localmente, tres equivalencias de otras plataformas no se probaron. Los resultados de aula no certifican ninguna implementación ni fuente de entropía. Próxima unidad: [módulo 10 — hash, HMAC, cifrado simétrico/asimétrico y KDF](../10-criptografia-aplicada/README.md).
