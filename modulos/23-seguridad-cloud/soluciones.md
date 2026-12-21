# Soluciones razonadas

[Índice](README.md) · [Evaluación](evaluacion.md)

1. VPS: proveedor físico/hipervisor, cliente invitado/configuración/datos y restore según contrato. PaaS delega operación adicional, no gobierno de datos. SaaS delega aplicación, no identidades y clasificación. Definir demostración de restauración y aceptación.
2. Identidades separadas, cuentas/entornos con scope, auditor sin deploy, deploy sin descifrar. En modelo IAM deny explícito, ausencia de allow o límite incompatible impiden acceso; cada proveedor tiene semántica y excepciones propias.
3. Issuer fija autoridad; audience receptor; subject identidad; TTL limita tiempo. firma alterada o audiencia/subject incorrecto se rechaza. Caso local Ed25519 no valida OIDC real.
4. /25 está contenido en /24; para 10.23.1.130 gana /25 si ruta válida. SG se suele evaluar con seguimiento de conexión; ACL stateless exige reglas de retorno; se prueban ambas direcciones.
5. Proxy 443, API privada, DB privada, trabajador aislado, administración y backup distintos. Autorización del objeto además de red. Rechazos en flujos, objetos y metadatos.
6. DEK cifra contenido, KEK protege DEK, AAD autentica contexto. Rewrap cambia envoltura y no ciphertext; clave antigua o contexto distinto falla. KMS real agrega autoridad, auditoría, política, disponibilidad, custodia y estado.
7. Crear nueva versión, distribuir/validar, cambiar consumidor, observar, revocar antigua; mantener recuperación y política de hold. Ubicación de backup/log/soporte además del primario. Evaluar contrato y marco aplicable con fuentes vigentes.
8. Una cadena con checkpoint independiente detecta truncamiento; una cadena por sí sola no prueba completitud. Drift indica discrepancia. Plan revisado no garantiza apply ni conoce todos los estados. State es sensible; CAS evita sobrescritura stale en laboratorio.
9. 43.200 × 0,001 = 43,2 minutos. 0,999 × 0,999 = 0,998001, bajo supuestos de independencia. HA común puede tener dependencia única; medir en contexto.
10. RPO 18 > 15 min, falla; RTO 90 < 120 min, cumple en escenario. SQLite restore coincide en hash con documento del snapshot y difiere de origen actualizado; no prueba PostgreSQL. Fencing evita dos primarios con autoridad de escritura.
11. Comparar scope IAM, red, clave, residencia, exportación, restore, soporte, límites y costo. No elegir por nombre o reputación; no afirmar zonas disponibles o SLA sin verificación.
12. Gate local 31/57, 26 no ejecutados. Estado PENDIENTE. Requiere autorización, evidencia de staging, evaluación de riesgo, presupuesto, responsable y rollback. No habilita producción.
