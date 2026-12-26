# 09. Población, muestra y selección reproducible

[Índice](README.md)

**Objetivo: entender muestreo sin asumir representatividad.**

## Desarrollo

La población es conjunto de unidades elegibles con periodo y reglas de inclusión. El marco muestral es enumeración de esas unidades; si faltan elementos, muestra sesgada. Usar censo cuando población pequeña/criterio crítico y sea seguro; muestra aleatoria para estimar bajo supuestos; dirigida por riesgo para encontrar brechas, sin inferencia estadística poblacional. No confundir selección conveniente con aleatoria.

El laboratorio sample recibe IDs ficticios sin duplicados, tamaño y semilla; ordena para que reordenar entrada no modifique resultado, utiliza random.Random, reproducibilidad dentro de versión. No usa RNG criptográfico; semilla fijada después de congelar marco evitando selección oportunista. Si k>n, rechaza. Registrar population hash, fecha, semilla, k, exclusiones y representación. 

Ejemplo nómina: población 1.000 registros ficticios de revisión de acceso; seleccionar muestra de 30 para evidencias de proceso, no abrir datos personales. Si hay 8 países con políticas distintas, estratificar o evaluar todos de alto riesgo. Si marco no cubre bajas, no inferir revocación.

## Práctica y referencias

Ejercicio: repetir selección con lista invertida, comprobar resultado, introducir duplicado. Referencias 53A profundidad/cobertura; metodología estadística de aula.

[Fuentes oficiales](referencia/fuentes.md).
