# Evaluación del módulo 02

[Volver al módulo](README.md)

**Dedicación:** 90–120 minutos. Puntaje: 100. Resuelve sin consultar las soluciones. Puedes consultar los programas y las fuentes; entrega razonamiento propio, no solo resultados. No se necesita acceso administrativo ni a sistemas terceros.

## Parte I — Conceptos (30 puntos, 5 cada uno)

1. Un servidor ARM y una estación x86-64 ejecutan el mismo programa Python. Explica qué permite esa portabilidad, qué es la ISA y qué no se puede concluir sobre microarquitecturas y rendimiento.
2. Representa 258 (entero sin signo de 16 bits) en binario, hexadecimal, big endian y little endian. Explica cómo 258 se reduce al representar el resultado en 8 bits.
3. Explica la diferencia entre PC, registro general y RAM. Distingue interrupción externa de excepción síncrona y describe para qué necesita el kernel recuperar control.
4. Con páginas de 16 bytes, espacio A: página virtual 3 → marco físico 2 con rw; espacio B: página virtual 3 → marco 4 con r. Calcula las dos traducciones de la dirección virtual 54. ¿Qué sucede si B intenta escribir?
5. Describe qué garantiza y qué no garantiza una actualización de archivo mediante temporal, flush, fsync y reemplazo. Explica por qué se necesita probar la restauración.
6. Distingue Secure Boot, ejecución en modo usuario y cifrado de disco. ¿Por qué ninguno por sí solo garantiza confidencialidad de información en una aplicación?

## Parte II — Programación (40 puntos, 10 cada uno)

7. A partir de [representacion.py](codigo/representacion.py), construye registro de «año», desglosa la cabecera y escribe una prueba que rechace un byte adicional. Explica por qué la longitud se calcula después de codificar.
8. Diseña un programa para el simulador CPU que almacene 11+17 en RAM[3], recupere el valor en B y termine. Incluye traza y un caso de prueba que verifique que no acepta RAM[-1].
9. Crea dos espacios en el modelo de memoria, con VA 20 ubicándose en distintos marcos. Comprueba que la escritura en uno no altera el otro. Agrega una página compartida de solo lectura para B y explica qué ocurre si A modifica sus bytes.
10. En el laboratorio de persistencia, verifica que intentar almacenar `monto=3.5` no cambia el registro existente. Plantea una prueba adicional para un fallo de reemplazo y distingue su alcance de un fallo eléctrico.

## Parte III — Caso integrador (30 puntos)

11. (20) SAD, empresa ficticia, recibe en su portal registros binarios y los convierte en archivos de trabajo. Un error de longitud puede ocasionar rechazos incorrectos y una caída puede perder un registro. Dibuja un flujo desde bytes recibidos hasta persistencia. Identifica cuatro controles en capas distintas; justifica qué riesgo reducen, cómo verificarlos, y un límite explícito de cada uno.
12. (10) Ejecuta el perfil local y propone dos afirmaciones sustentadas por su salida y cuatro que no están sustentadas (p. ej., estado de parches, política del arranque). Especifica evidencia adicional necesaria para una de las afirmaciones no sustentadas, sin recolectarla de sistemas no autorizados.

## Entrega

Incluye un documento con tus respuestas, código propio, comandos, versión del entorno, salida y distinción entre expectativas y pruebas observadas. Mantén archivos dentro de un espacio de trabajo local y no entregues credenciales ni metadatos de producción. La [rúbrica](soluciones.md) describe la evaluación.
