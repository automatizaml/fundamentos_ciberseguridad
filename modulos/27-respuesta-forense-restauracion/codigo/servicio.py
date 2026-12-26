"""Aceptación de servicio con controles funcionales y negativos."""
def gate(controls):
    expected={"integrity","functional","tenant_negative","auth_negative","monitoring","rollback","owner"}
    missing=sorted(k for k in expected if controls.get(k) is not True)
    return {"state":"RECOVERY_CANDIDATE" if not missing else "HOLD","missing":missing}
