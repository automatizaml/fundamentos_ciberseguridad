# Glosario del módulo 02

[Volver al módulo](README.md)

| Concepto | Significado en este curso |
|---|---|
| Arquitectura de instrucciones (ISA) | Contrato entre software y procesador que define instrucciones, registros y semántica observable |
| Microarquitectura | Organización interna de una implementación de ISA |
| Bit y byte | Unidad binaria y conjunto de bits; aquí byte de ocho bits |
| Endianidad | Orden de los bytes de un valor multibyte |
| Serialización | Conversión de una estructura a una representación almacenada o transmitida |
| Registro de CPU | Almacenamiento interno rápidamente accesible por la CPU |
| PC | Contador de programa, asociado a la posición de las instrucciones |
| Excepción | Evento síncrono asociado a la ejecución de una instrucción |
| Interrupción | Evento que transfiere control, comúnmente asociado a un origen externo al flujo de instrucción |
| RAM | Memoria de acceso aleatorio; la RAM habitual pierde contenido sin alimentación |
| Caché | Copia destinada a reducir latencia de acceso; distintos niveles y mecanismos |
| Dirección virtual/física | Identificador de ubicación en el espacio visible y en el espacio físico respectivamente |
| MMU | Unidad de gestión de memoria que participa en traducción y protección |
| TLB | Caché de traducciones de direcciones |
| Página/marco | Bloque virtual/bloque físico de tamaño correspondiente en un modelo paginado |
| Permisos R/W/X | Lectura, escritura y ejecución |
| W^X | Política que restringe escritura y ejecución simultáneas; su alcance depende de implementación |
| Fallo de página | Excepción relacionada con acceso a página; no implica necesariamente error fatal |
| Sistema de archivos | Estructuras y mecanismos de organización de archivos y metadatos |
| Atomicidad | Operación que se observa como una transición indivisible dentro de garantías definidas |
| Durabilidad | Persistencia de resultados frente a fallos bajo supuestos especificados |
| Firmware | Software de bajo nivel asociado a la plataforma o dispositivos |
| Secure Boot | Verificación de componentes durante arranque según una política de confianza |
| Modo usuario/kernel | Niveles de ejecución que diferencian operaciones permitidas |
| Límite de confianza | Frontera donde cambian supuestos de acceso, identidad o control |

No confundir permisos de página con autorización de aplicación, Secure Boot con cifrado de discos, ni un formato bien validado con un dato autenticado.
