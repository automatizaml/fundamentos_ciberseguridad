"""Política central de aula. TOML opcional no contiene secretos."""
from dataclasses import dataclass, fields
from pathlib import Path
import tomllib

@dataclass(frozen=True)
class Policy:
    session_seconds: int = 900
    session_limit: int = 5
    login_attempts: int = 8
    tenant_user_limit: int = 20
    tenant_asset_limit: int = 20
    require_manager_mfa_for_identity_admin: bool = False

    def __post_init__(self):
        if type(self.require_manager_mfa_for_identity_admin) is not bool:
            raise ValueError("política MFA requiere booleano")
        bounds={"session_seconds":(300,1800),"session_limit":(1,5),
                "login_attempts":(3,12),"tenant_user_limit":(3,60),"tenant_asset_limit":(1,40)}
        for name,(lo,hi) in bounds.items():
            v=getattr(self,name)
            if type(v) is not int or not lo<=v<=hi:
                raise ValueError("configuración fuera de límites: "+name)

    @classmethod
    def load(cls,path=None):
        if path is None: return cls()
        with Path(path).open("rb") as f:
            data=f.read(4097)
        if len(data)>4096: raise ValueError("configuración demasiado grande")
        raw=tomllib.loads(data.decode("utf-8"))
        if set(raw)!={"policy"} or not isinstance(raw["policy"],dict):
            raise ValueError("sección de configuración desconocida")
        if set(raw["policy"])-{f.name for f in fields(cls)}:
            raise ValueError("parámetro de configuración desconocido")
        return cls(**raw["policy"])
