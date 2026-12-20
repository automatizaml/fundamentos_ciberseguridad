# Lección 1.1 — ¿Qué estamos tratando de proteger?

[Inicio del módulo](README.md) · [Siguiente](02-propiedades-seguridad.md)

## 1. El problema fundamental

Un computador ejecuta instrucciones sobre datos. Una organización utiliza muchos computadores para realizar procesos: registrar ventas, calcular remuneraciones, atender clientes o supervisar una línea de producción. Una interrupción o manipulación puede impedir esos resultados, aunque el equipo siga encendido.

La seguridad no es sinónimo de antivirus. En este curso entenderemos la ciberseguridad como una disciplina que permite gestionar riesgos sobre los sistemas digitales, sus comunicaciones, identidades, datos y servicios, con el propósito de preservar su operación y proteger a las personas y organizaciones. Las decisiones se basan en activos, amenazas, controles y evidencias, no en el número de herramientas instaladas.

Imagina un portal que permite descargar una liquidación de remuneraciones. Para que una persona reciba su documento legítimo, deben funcionar al menos:

- una identidad que corresponde al trabajador;
- un mecanismo de autenticación que la comprueba;
- una regla que decide a qué documento puede acceder;
- una aplicación que obtiene el documento correcto;
- almacenamiento que conserva su contenido;
- comunicaciones y servicios disponibles.

Un fallo en cualquiera puede afectar el objetivo del sistema. Una conexión cifrada puede transportar perfectamente una respuesta indebida: la criptografía de transporte no repara un fallo de autorización. La seguridad es una propiedad del conjunto y de sus interacciones, no sólo de cada pieza.

## 2. Seguridad informática, de la información y ciberseguridad

Son conceptos relacionados, con fronteras que dependen del contexto. Para este curso utilizaremos la siguiente distinción de trabajo:

| Concepto | Foco | Ejemplo |
|---|---|---|
| Seguridad de la información | Protección de la información, incluso fuera de soportes digitales | Prohibir que se dejen expedientes impresos en un lugar de acceso público |
| Seguridad informática | Protección de los componentes informáticos y sus configuraciones | Controlar permisos de carpetas, configurar el sistema operativo |
| Ciberseguridad | Riesgo en sistemas digitales interconectados, procesos e impactos asociados | Proteger un portal, sus identidades, su disponibilidad y las conexiones con proveedores |

No existe una única frontera rígida entre las tres. El vocabulario debe servir para delimitar responsabilidades y no para inventar compartimentos artificiales. Las definiciones de NIST pueden consultarse en [R01](../../docs/referencias.md).

## 3. Evolución y cambio de la superficie de exposición

En sistemas aislados, gran parte de la preocupación era quién podía utilizar una máquina y sus archivos. Al incorporar redes, los equipos pudieron comunicarse sin compartir ubicación física. Apareció la necesidad de administrar protocolos, rutas, confianza entre equipos y exposición de servicios.

Las aplicaciones web añadieron navegadores y servidores; las APIs (interfaces de programación de aplicaciones) permiten que diferentes programas se comuniquen. La nube añadió responsabilidades de proveedores, identidades de servicios y configuraciones definidas por software. Las arquitecturas actuales también incorporan dependencias de terceros, ambientes de integración y asistentes de IA.

La consecuencia no es que la tecnología antigua sea intrínsecamente segura ni que cada tecnología nueva sea peligrosa. Cada capa trae funciones, ventajas y posibles fallas. Una API bien diseñada puede reducir la exposición de una base de datos al exigir autorización y validar las operaciones; una API que confía en una identidad sin validar puede crear una nueva exposición.

## 4. Un recorrido técnico: de una solicitud a una respuesta

```mermaid
flowchart LR
    U["Persona autorizada"] -->|Solicitud| B["Navegador"]
    B -->|Comunicación| P["Portal web"]
    P -->|Comprobar identidad y permisos| I["Servicio de identidad"]
    P -->|Consultar documento autorizado| D["Almacenamiento"]
    D --> P
    P -->|Respuesta| B
    P -->|Evento| L["Registro"]
```

Este dibujo no demuestra que el sistema sea seguro. Nos permite formular preguntas: ¿quién administra el servicio de identidad? ¿qué información cruza cada conexión? ¿por qué el portal confía en la respuesta? ¿qué ocurre si el documento no pertenece al usuario? ¿cómo podemos detectar una decisión incorrecta?

Una condición de seguridad útil debe poder comprobarse. Por ejemplo: «el usuario de prueba A no puede obtener el documento del usuario de prueba B». En capítulos posteriores aprenderemos a diseñar pruebas automatizadas para convertir esta frase en evidencia objetiva.

## 5. Áreas profesionales y colaboración

| Rol o disciplina | Contribución |
|---|---|
| Ingeniería de seguridad | Diseña controles y arquitecturas; compara alternativas y sus límites |
| Seguridad de aplicaciones (AppSec) | Identifica y previene fallas desde el diseño hasta el despliegue |
| Administración segura de infraestructura | Configura redes, servidores, identidades, actualizaciones y respaldos |
| Evaluación técnica autorizada | Comprueba hipótesis dentro de un alcance y documenta resultados |
| SOC y defensa | Observa eventos, investiga alertas y mejora detecciones |
| Respuesta a incidentes y forense | Contiene incidentes, preserva evidencia, recupera y aprende |
| Gobierno, riesgo y cumplimiento | Define responsables, criterios, prioridades y obligaciones aplicables |

Las fronteras de estos roles pueden variar entre organizaciones. En una pyme, una persona puede ejercer varias funciones. Sin embargo, el diseño de una separación de responsabilidades sigue siendo importante.

## 6. Comprobación de comprensión

1. ¿Por qué un portal puede tener certificado TLS válido y aun así exponer datos?
2. ¿Por qué un software de respaldo instalado no garantiza recuperación?
3. Identifica tres componentes de la empresa ficticia que no son el servidor de aplicaciones pero pueden comprometer su operación.

**Resultado esperado:** explicar los mecanismos y sus dependencias, no enumerar marcas comerciales.

**Fuente:** [R01 y R02](../../docs/referencias.md).
