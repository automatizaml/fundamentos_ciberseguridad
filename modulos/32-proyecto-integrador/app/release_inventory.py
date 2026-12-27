"""Inventario CycloneDX 1.6 de distribuciones Python instaladas en venv aislado.

No es SBOM completa del contenedor ni attestación; no enumera rutas, URLs de
instalación, credenciales o metadata privada. Gate de auditoría conservador.
"""
import argparse
import importlib.metadata as md
import json
import os
import re
import sys
import sysconfig
from pathlib import Path
from urllib.parse import quote
from .crypto import canonical,sha,write_private
from .supply import manifest

def require(ok,code):
    if not ok:raise ValueError(code)

def norm(name):
    require(isinstance(name,str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}",name),"PACKAGE_NAME")
    return re.sub(r"[-_.]+","-",name).lower()

def component_inventory(distributions):
    components={}
    for d in distributions:
        name=norm(d.metadata["Name"]);v=d.version
        require(isinstance(v,str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.+!_-]{0,127}",v),"PACKAGE_VERSION")
        require(name not in components,"DUPLICATE_PACKAGE")
        purl=f"pkg:pypi/{quote(name,safe='-')}@{quote(v,safe='.-_')}"
        components[name]={"type":"library","name":name,"version":v,"purl":purl,"bom-ref":purl}
    require(bool(components),"EMPTY_INVENTORY")
    return {"bomFormat":"CycloneDX","specVersion":"1.6","version":1,
            "metadata":{"component":{"type":"application","name":"LAB32","version":"2.1"},
                        "properties":[{"name":"lab32:scope","value":"installed-python-distributions-only-no-dependency-graph"}]},
            "components":[components[k] for k in sorted(components)]}

def local_inventory():
    require(sys.prefix!=sys.base_prefix,"ISOLATED_VENV_REQUIRED")
    require(not any(p.is_symlink() for p in (Path(sys.prefix)/"pyvenv.cfg",)),"VENV_CONFIG")
    cfg=(Path(sys.prefix)/"pyvenv.cfg").read_text().lower()
    require("include-system-site-packages = false" in cfg,"SYSTEM_SITE_PACKAGES")
    return component_inventory(md.distributions(path=[sysconfig.get_path("purelib")]))

def audit_summary(raw,inventory):
    """No fix; omitted/skipped/invalid data is HOLD, never a green result."""
    require(isinstance(raw,dict) and isinstance(raw.get("dependencies"),list),"AUDIT_FORMAT")
    expected={c["name"]:c["version"] for c in inventory["components"]}
    seen={};reported_entries=0;affected=0;skipped=0;advisories={}
    for dep in raw["dependencies"]:
        require(isinstance(dep,dict),"AUDIT_DEPENDENCY")
        name=norm(dep.get("name"));require(name not in seen and name in expected,"AUDIT_COVERAGE")
        seen[name]=True
        if "skip_reason" in dep:
            skipped+=1;continue
        require(dep.get("version")==expected[name] and isinstance(dep.get("vulns"),list),"AUDIT_VERSION")
        if dep["vulns"]:affected+=1
        for v in dep["vulns"]:
            require(isinstance(v,dict) and isinstance(v.get("id"),str) and re.fullmatch(r"[A-Za-z0-9_-]{1,100}",v["id"]),"ADVISORY_ID")
            fixes=v.get("fix_versions",[])
            require(isinstance(fixes,list) and all(isinstance(f,str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.+!_-]{0,127}",f) for f in fixes),"FIX_VERSION")
            reported_entries+=1
            record=advisories.setdefault((name,v["id"]),{"package":name,"version":expected[name],"id":v["id"],"reported_fix_versions":[]})
            record["reported_fix_versions"]=sorted(set(record["reported_fix_versions"]+fixes))
    missing=len(set(expected)-set(seen));findings=len(advisories)
    return {"packages":len(expected),"observed":len(seen),"unobserved":missing,"skipped":skipped,
            "findings":findings,"reported_entries":reported_entries,"affected_packages":affected,"gate":"PASS" if not (missing or skipped or findings) else "HOLD",
            "scope":"python-installed-distributions-only","advisories":[advisories[k] for k in sorted(advisories)]}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("action",choices=("inventory","audit-summary"))
    args=p.parse_args()
    root=Path(".lab32-release")
    try:
        require(not root.is_symlink(),"PRIVATE_PATH")
        if args.action=="inventory":
            root.mkdir(mode=0o700,exist_ok=False)
            inv=local_inventory();m=manifest()
            write_private(root/"sbom.cdx.json",canonical(inv))
            write_private(root/"manifest.json",canonical(m))
            print(json.dumps({"components":len(inv["components"]),"scope":inv["metadata"]["properties"][0]["value"],
                              "sbom_sha256":sha(canonical(inv)),"source_files":len(m["files"]),
                              "source_sha256":sha(canonical(m))},sort_keys=True));return 0
        from .agent_client import private_read
        from .log_reader import private_dir
        with private_dir(root):
            inv=json.loads(private_read(root/"sbom.cdx.json",2*1024*1024))
            result=audit_summary(json.loads(private_read(root/"audit.json",8*1024*1024)),inv)
        print(json.dumps(result,sort_keys=True));return 0 if result["gate"]=="PASS" else 1
    except Exception as e:print("HOLD_RELEASE: "+type(e).__name__);return 1
if __name__=="__main__":raise SystemExit(main())
