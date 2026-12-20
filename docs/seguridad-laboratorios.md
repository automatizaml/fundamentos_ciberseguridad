# Seguridad de los laboratorios

Las prácticas iniciales son locales, usan datos ficticios y no realizan conexiones externas. El módulo 04 permite solamente un par de sockets conectados localmente, creado por el propio programa para aprender framing, sin exponer servicios a terceros. El módulo 05 genera y analiza un PCAP sintético offline (no transmite ni reproduce tramas) y envía un único datagrama UDP entre dos sockets del propio proceso en 127.0.0.1. La captura de ese flujo es una ampliación opcional solo en una VM propia aislada, restringida al puerto seleccionado y con permisos ya autorizados. No se realizan escaneos, consultas de red externas ni cambios en configuración. El módulo 06 emplea sockets TCP, UDP y HTTP propios en 127.0.0.1 con puertos del SO, sin exposición externa, y modelos/PCAP sintéticos offline; la consulta curl se limita al servidor HTTP propio de vida acotada. No ejecuta DNS, DHCP, TLS ni QUIC reales. Las consultas DNS condicionales de referencia solo se podrán ejecutar en un futuro DNS autoritativo propio aislado específico sin recursión/forwarding externo; no se despliega en la unidad. No capturar tráfico vivo, reproducir tramas, cambiar interfaces, renovar leases ni consultar redes de terceros. Las futuras prácticas deben observar estos límites:

- Define por escrito qué activos, cuentas, personas, técnicas y horarios están autorizados. Que un servicio esté accesible por Internet no autoriza a probarlo.
- No uses IP, dominios, servicios, equipos, datos ni credenciales de terceros. Las pruebas serán sobre máquinas propias o entornos expresamente autorizados.
- Separa los entornos de laboratorio de la red doméstica y corporativa; no uses redes en modo puente para sistemas deliberadamente inseguros. No expongas sus puertos a Internet.
- No reutilices secretos reales ni montes directorios personales dentro de máquinas de prueba. Trabaja con copias y snapshots y restáuralos cuando termine el ejercicio.
- Para amenazas e incidentes utiliza eventos y artefactos sintéticos. No ejecutes muestras desconocidas en el anfitrión.
- Ante un resultado inesperado que pueda afectar terceros, detén la actividad, conserva la evidencia y revisa el alcance.

Cada práctica futura especificará productos, versiones, aislamiento, resultado esperado, recuperación y pruebas. La autorización es un requisito independiente del manejo técnico.
