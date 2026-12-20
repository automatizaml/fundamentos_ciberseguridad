# Registro de validación — Módulo 09

[Índice](README.md)

**Fecha:** 20-12-2026. Entorno de validación: Linux x86_64, Python 3.12.16. Sin dependencias de terceros; OpenSSL 3.5.10 únicamente para dos consultas de versión. El tiempo de ejecución depende del equipo. No se pilotó la dedicación estimada.

## Evidencias ejecutables

Desde la carpeta del módulo:
```bash
python3 -B -m unittest discover -s tests -v
```

Resultado observado: **Ran 125 tests — OK**. La suite incluye comprobaciones de valores conocidos, entradas rechazadas y propiedades sobre conjuntos de valores (varios casos contienen bucles; no se cuentan como tests independientes).

| Clase de test | Casos | Evidencia destacada |
|---|---:|---|
| Bits | 13 | Empaquetado, orden de bytes, rotación, round-trip y dominio |
| Modular | 14 | Bézout con signos, inversos, potencias y CRT |
| Primos | 11 | Límites, pseudoprimos, contraste con división para 0…9999 |
| Grupos | 9 | Unidades, órbitas, órdenes, generadores |
| GF | 10 | Vectores conocidos, inversos de los 255 elementos no nulos |
| Probabilidad | 11 | Racionales exactos, normalización binomial, Bayes |
| Entropia | 11 | Casos uniforme, sesgado, determinista, histograma |
| Azar | 10 | Conteos exactos de sesgo, reproducibilidad, dominios y rango |
| Colisiones | 10 | Probabilidades exactas, aproximación y saturación |
| Puente | 5 | Identidad RSA para los 55 residuos, coincidencia DH pública |
| Curva | 12 | Identidad, opuesto, pertenencia, orden y asociatividad de los 19³ tríos |
| Polinomios | 9 | Reducción negacíclica, distributividad, ruido explícito |
| **Total** | **125** | **Aprobados** |

Adicionalmente:

- Los doce programas `codigo/*.py` se ejecutaron individualmente y finalizaron correctamente.
- Los doce bloques Python de los laboratorios se ejecutaron desde la carpeta del módulo con comprobaciones/asserts. Resultado: doce aprobados.
- Se evaluaron las 387 expresiones de los catálogos A–D al generarlas, incluyendo errores de dominio esperados. Resultados de funciones aleatorias limitados a longitud y predicados, no valores secretos; los cálculos de conteo son exactos.
- Se ejecutaron 37 comandos Python de E y dos consultas de versión OpenSSL; no se ejecutaron las tres alternativas de plataforma (Windows/macOS). Algunas filas de E son ejecuciones repetidas de una suite o de un programa, no implementaciones adicionales.
- Las doce recetas de F guían el diagnóstico y no constituyen doce tests adicionales.
- Se revisaron los resultados de los problemas de evaluación y los enlaces locales. No se verificó visualmente el renderizado de todas las ecuaciones en GitHub.

## Límites y riesgos que quedan fuera de la prueba

La suite prueba propiedades de modelos definidos y casos concretos, no corrección formal universal. El módulo no implementa generación de claves, esquemas de cifrado/firmas, protocolo real, certificación de entropía, validaciones de interoperabilidad, ni tiempo constante. Python usa enteros de precisión arbitraria y una biblioteca generalista, no promesa de resistencia lateral para nuestras funciones. La consulta de azar del SO no demuestra calidad de la fuente a partir de muestras; el histograma de una secuencia no verifica independencia. No se probó hardware criptográfico, otros intérpretes ni otros sistemas operativos. El modelo de polinomios es un anillo pequeño, no ML-KEM. No usar el material de juguete para seguridad real.

En caso de diferencias, registra versión, comando y salida mínima (sin datos sensibles), reproduce el caso con entradas sintéticas, distingue defecto de código de error en la hipótesis y añade un test de regresión.
