# Lección 16 — osquery, Sysmon, Wazuh y herramientas de recolección: selección

[Índice](README.md) · [Anterior](15-inventario.md) · [Siguiente](17-xdr.md)

## Desarrollo técnico

osquery expone información del sistema en tablas virtuales SQL, schedule y resultados diferenciales según configuración; no es DB de todo el histórico ni EDR completo. Una consulta snapshot puede perder eventos entre corridas; tablas evented dependen de plataforma/config y sensor. Sysmon registra telemetría detallada de Windows según reglas, no motor de respuesta. Wazuh agentes/manager/indexer/dashboard, FIM, inventario y análisis; capacidades exactas dependen versión. Velociraptor usa artifacts para recolección/investigación autorizada, con sensibilidad y alcance. Un producto puede requerir privilegios; pondera beneficio y riesgo, costo y OS soportado.

Tabla: evento proceso→sensor endpoint, estado paquete→inventario, regla archivo→FIM/YARA sobre material autorizado, consulta histórica→SIEM/XDR, evidencia específica→recolección autorizada y custodia. No mezclar herramientas en un agente todopoderoso. En aula no se instaló ninguna; usar perfiles de JSON y catálogos de consulta limitados. Si plataforma no soporta Windows Server legado, no instalar con privilegios sin plan; documenta alternativa y riesgo. No exportar listas procesos, comandos o credenciales de un equipo real a ChatGPT/GitHub. En staging verificar mínimo acceso, salud, versión, fuente, tratamiento de datos, rendimiento y restauración. Comparar tres herramientas según cobertura real, no nombres.

## Práctica y evidencia

- [Laboratorio 09: normalizar](laboratorios/09-normalizar.md) · [Código](codigo/normalizar.py)
- [Laboratorio 06: cobertura](laboratorios/06-cobertura.md) · [Código](codigo/cobertura.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R769, R771, R772, R792, R795 en el [catálogo de fuentes](../../docs/referencias.md).
