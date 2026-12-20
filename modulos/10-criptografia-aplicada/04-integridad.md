# 10.4 — Hash de archivos, serialización, manifiestos y verificación

[Índice](README.md) · [Anterior](03-sha3-shake.md) · [Siguiente](05-hmac.md)

**Objetivos:** definir qué bytes se verifican, transmitir/manifiestar con referencia de confianza, comprender árboles de Merkle y límites de hash de contenido. [Laboratorio](laboratorios/10B-integridad.md).

## 1. Hash incremental y límites de memoria

Un hash de un archivo de 600 MiB no exige reservar 600 MiB de RAM: inicializar un objeto SHA-256, leer bloques de 64 KiB y llamar update. El estado de hash se conserva entre llamadas; la segmentación de update no cambia el resultado. Para 600 MiB son 9600 lecturas de 64 KiB si el archivo no cambia. El tiempo I/O es parte importante; verificar tamaño, identidad del archivo, cambios concurrentes y fuente de bytes. Procesar una copia congelada o snapshot consistente; si un proceso escribe el archivo mientras lees, se puede obtener un digest de una combinación de estados que nunca fue una versión válida. No usar un hash posterior a una transferencia como única prueba: comparar con valor obtenido por canal autenticado.

En `integridad.py` un stream de BytesIO simula objetos; limita a 1 MiB. `manifest` acepta IDs simples ASCII, no rutas; se evita abrir directorios o seguir symlinks. Reglas de laboratorio: ningún archivo real, datos de corporación o sistema de usuario. Un sistema real debe definir tratamiento de symlinks, errores de lectura, metadatos, permisos, paths relativos y normalización, snapshots y límites de tamaño; no aplicar el script como herramienta productiva.

## 2. Codificación no es canonización

El texto visible «café» puede codificarse de formas distintas. NFC almacena é como U+00E9, NFD como U+0065 U+0301. JSON `{"a":1,"b":2}` y `{ "b":2, "a":1 }` tienen valores equivalentes para una aplicación que interpreta objeto, distintos bytes. Si una especificación autentica bytes de HTTP, deben verificarse exactamente esos bytes antes de parsear; no reinterpretar y volver a serializar. Si la especificación autentica un documento lógico, definir canonización con norma (ej., JCS RFC 8785 para JSON compatible), tipos, codificación, Unicode, números, orden y rechazo de duplicados.

```python
import hashlib,json,unicodedata
a="café"
b=unicodedata.normalize("NFD",a)
assert a.encode()!=b.encode()
assert unicodedata.normalize("NFC",b)==a
x=b'{"a":1,"b":2}'
y=b'{ "b":2, "a":1 }'
assert json.loads(x)==json.loads(y)
assert hashlib.sha256(x).digest()!=hashlib.sha256(y).digest()
```

JSON sort_keys y separadores por sí solos no implementan JCS para todos los números, caracteres y casos borde. Si firman dos plataformas distintas, elaborar vectores y un perfil de acuerdo. No normalizar arbitrariamente bytes de un contrato ya firmado; cambia la evidencia. No truncar o decodificar con errors='ignore' ante bytes inválidos. La evidencia debe indicar si se verificó archivo bruto original, PDF final, manifest de revisión o JSON canonizado.

## 3. Manifiesto, identificadores y tamaño

Un manifiesto para dos objetos contiene (id, tamaño, algoritmo, digest, versión). El script retorna un mapa local id→(tamaño,digest). La comparación presenta faltantes, añadidos y modificados. Verificar que los nombres no colisionen en sistemas case-insensitive, caracteres engañosos o rutas normalizadas, usar identificador estable. Si M y el manifiesto se pueden alterar a la vez, se necesita firma, MAC, almacenamiento protegido o referencia separada. Un atacante con capacidad de restaurar versión antigua válida también puede presentar un manifiesto previo auténtico: versión monotónica o historial externo son parte del control.

En una cadena hash de eventos E_i, H_i=H(dominio||H_{i−1}||frame(E_i)), cambiar un evento altera estado siguiente. No impide truncamiento de cola ni regeneración de toda la cadena si no hay ancla independiente. Firma o checkpoint confiable, tiempo y secuencia de eventos son esenciales. Para un árbol Merkle binario, se suele distinguir hoja H(0x00||frame(dato)) y nodo H(0x01||h_izq||h_der). Con 8 hojas completas se requieren 7 nodos internos; una prueba de inclusión de una hoja usa 3 hashes hermanos (96 bytes para SHA-256) más posición, tamaño y raíz de confianza. La raíz no demuestra que el dataset contiene todas las transacciones esperadas: solo integridad relativa al compromiso. Si número impar y política de duplicación/árbol no especificados, dos sistemas calculan distintas raíces. No desarrollar tu propio protocolo de transparencia.

## 4. Privacidad y deduplicación

Un hash no es anonimización de datos de baja entropía. Si se publica un hash determinista de un identificador de universo pequeño, alguien puede reconocer valores probables. Un índice de igualdad de hash permite detectar duplicados. Cifrado determinista también filtra igualdad. La estrategia de búsqueda sensible obliga a analizar exposición: token de búsqueda con clave y dominio separado aún filtra frecuencias; usar servicio autorizado que descifra únicamente resultados permitidos, o diseño criptográfico especializado. Para documentos de RRHH, no registrar hash de atributos previsibles en telemetría indiscriminada. Verificar que los índices vectoriales y embeddings tienen política de acceso y retención; pueden derivar información del contenido, no quedan protegidos solo porque PDF original se cifre.

**Consolidación:** ejecuta el manifiesto con dos IDs; simula cambio, supresión y adición. Especifica cómo se protegería el manifiesto, quién escribe su versión, y cómo una restauración comprobaría consistencia de metadata y objeto. No declares integridad por haber creado el digest. Referencias R130, R131, R147 (JCS), R145 (protección de almacenamiento).
