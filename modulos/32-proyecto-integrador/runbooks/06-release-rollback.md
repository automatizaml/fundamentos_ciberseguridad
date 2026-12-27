# Runbook 06 · Release y rollback

1. Confirmar alcance, commit, cambios, amenazas y requisitos. Conservar baseline de staging.
2. Ejecutar tests, demo, ops, supply; recolectar hash y resultado. No cambiar esperado sin revisión.
3. Generar lock con hashes, fijar digest de imagen, SBOM formal, revisar avisos/advisories y resultado de SCA/SAST/secret scan local autorizado; exceptions con owner/expiry.
4. Construir artefacto, verificar provenance y firma con identidad confiable; demo usa Ed25519 efímera, no release.
5. Staging aislado: Docker, PG, proxy, red, TLS, monitoreo, RLS, flujos, carga acotada, backups y restore, revisión jurídica y proveedor. Registrar pruebas fallidas. Si readiness falla o negativa de tenant revela contenido, HOLD.
6. Migraciones compatibles y snapshot, decisión de rollback/forward fix y datos posteriores. Canario sólo con permiso, objetivos y guardas definidos. No hay despliegue automático incluido.
7. Ante anomalía, pausar, preservar contexto, revertir binario sólo si compatible; si datos/migración requieren restore, no sobrescribir y aplicar runbook 04. Verificar recuperación y comunicar según procedimiento.
8. Revisar cambios y métricas tras release. Gate no puede emitir "cumple"; aprobación de responsables, evidencia vigente, retest y controles legales siguen necesarios.
