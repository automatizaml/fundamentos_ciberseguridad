# 19.18 — Autorización por función y propiedad: mass assignment, DTO y schemas

[Índice](README.md) · [Laboratorio 18](laboratorios/L18-propiedades.md) · [Código](codigo/propiedades.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

Una API puede autorizar correctamente el objeto y permitir un cambio que el actor no debería realizar. El riesgo de autorización por propiedad aparece cuando el cliente controla atributos que representan autoridad, tenant, estado o datos internos, o cuando la salida serializa propiedades innecesarias. La llamada "mass assignment" surge si una operación vincula automáticamente un objeto de entrada a una entidad persistente sin lista explícita de atributos/acciones. Broken Function Level Authorization se refiere a acciones o rutas que permiten facultades no otorgadas aunque haya autenticación. Diseñar esquema por operación y política de negocio, no reutilizar el objeto completo de DB para input/output.

Ejemplo en Firmatraza: editar título de borrador no implica cambiar estado a firmado, actor de firma, tenant, ID, permisos o historial. Define contrato exacto: solo título, string 1–80, recurso propio, actor autor, estado borrador. Rechazar propiedades extra o ignorarlas de forma documentada según contrato; para operaciones sensibles preferir rechazo para detectar ambigüedad y errores de cliente. No actualizar objeto con un diccionario arbitrario ni confiar en que el frontend no muestre campos. Si el esquema valida campos y tipos, falta validar significado: un id positivo puede referir recurso no autorizado. Una estructura JSON puede tener claves repetidas; distintos parsers pueden resolver de modo diferente. Establecer una política única de interpretación, minimizar puntos de parsing y rechazar ambigüedad donde corresponda.

DTO de salida debe incluir lista de campos permitidos por finalidad. Un usuario que ve documento no necesariamente ve todos los detalles (fuente, ACL, nombre de bucket, claves, datos de firma). Proyecciones de ORM (módulo 18), serialización y caches deben coincidir; no enviar datos sensibles al navegador para ocultarlos con CSS. Las rutas administrativas requieren política independiente y separación de funciones, nunca derivar rol de parámetro de petición. Proteger endpoints internos de batch, imports, celery/jobs, export, y handlers equivalentes a la ruta principal.

En propiedades.py se usa obtener para autorización y replace sobre dataclass inmutable de fixture. Valida exactamente {'titulo'} y límites. Devuelve DTO nuevo sin modificar fixture, no persiste cambios; la API ASGI mantendrá cambios en diccionario privado por instancia para practicar atomicidad de decisión y estado observado. Una propiedad extra estado o tenant causa ValueError antes de modificación. En app real, ORM y Pydantic permiten definir modelos de entrada separados, p. ej. extra forbidden y tipos/validadores estrictos, más autorización y transacción a nivel servicio; no confundir validación de Pydantic con ACL. Verificar que error no muta objeto y que respuesta no incluye campos fuera de contrato.

**Ejercicio:** define contratos separados para actualizar título, confirmar firma y consultar resumen. Enumera permiso, estado exigido, atributos editables, salida y evento esperado. No copies el mismo esquema para todas las operaciones.

## Referencias

R358, R360, R361; consultar [fuentes primarias](../../docs/referencias.md).
