# 32 · Detección defensiva, SIEM y respuesta escalonada

Una métrica 5xx elevada es señal; un evento auth_failed repetido es señal, no atribución. La correlación usa fuentes distintas: proxy, aplicación, DB, host, identidad, red y monitor. En el modelo sólo hay métricas agregadas y eventos autorizados transaccionales; no enviar a Wazuh/Suricata/SIEM ni recolectar logs reales. Ampliar con módulos 24–26.

| Señal | Hipótesis alternativas | Triage |
|---|---|---|
| 429 login | abuso, usuarios confundidos, limitador compartido | comparar volumen y ventana; no revelar usuarios |
| 5xx lecturas | tag corrupto, llave ausente, bug, DB caída | revisar versión y salud, preservar evidencia |
| 404 cross | autorización trabaja o cliente equivocado | contrato de API y negativos sintéticos |
| ready 503 | DB, cuarentena, error de startup | no forzar readiness |
| auditoría inválida | corrupción, cambio no autorizado, llave errónea | contener y comparar ancla externa |

Una regla debe tener dueño, fuente, umbral e instrucciones; evaluar ruido y falsas negativas. No bloquear IP automáticamente sin evaluar efectos sobre NAT/usuarios. El equipo SOC investiga y escala, seguridad decide contención autorizada y negocio evalúa continuidad. NIST SP 800-61 Rev.3 integra respuesta a incidentes en gestión de riesgos; ver [R1009](referencia/fuentes.md#r1009).

El runbook de incidente diferencia detección, clasificación, contención, recuperación y revisión. El ejercicio de mesa no ejecuta malware, ni respuesta real ni reportes.
