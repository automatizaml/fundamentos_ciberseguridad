# 17.17 — Procedencia, SLSA y cadena de confianza del build

[Índice](README.md) · [Laboratorio Q](laboratorios/Q-procedencia.md)

**Objetivo:** distinguir consistencia de una declaración, autenticidad de quien la produce y evidencia de aislamiento.

Una declaración de procedencia describe cómo se produjo un artefacto: identidad de salida, materiales, plataforma de build, parámetros y referencia de fuente. Permite relacionar una salida con el pipeline que la construyó. Sin confianza en el emisor, una declaración JSON puede corresponder a una ficción; si los materiales, salida y declaración son reemplazables por el mismo actor, sus hashes pueden seguir siendo internamente consistentes.

procedencia.py genera un objeto simplificado: builder-lab-v1, huella del manifiesto de fuentes, subject hash del ZIP, listado de materiales y tipo ZIP_STORED. verificar recalcula y compara contenido, además de comprobar que los miembros del archivo corresponden al manifiesto esperado. Al cambiar el nombre del builder o el subject no coincide. Si se vuelve a declarar un ZIP construido con otro README usando materiales originales, la verificación de miembros lo rechaza. Pero un actor que controla materiales, salida y declaración podría producir otra combinación consistente. No se firma, ni se comprueba un log confiable, identidad del builder o aislamiento del pipeline.

## SLSA como referencia, no certificación

SLSA v1.2 describe tracks de seguridad de cadena de suministro. En el Build Track, L0 no ofrece garantías del nivel, L1 requiere procedencia que documente la construcción, L2 añade platform hosted y procedencia firmada bajo los requisitos aplicables, y L3 refuerza el aislamiento/precisión del build según la especificación. No confundir estos niveles con madurez de gestión de una empresa, ASVS o una etiqueta que se asigna porque se generó JSON. Leer requisitos completos de la versión, incluido modelo de amenazas, plataforma y validación por consumidor. Hay también Source Track en la revisión 1.2. El ejercicio no pretende conformidad ni asigna nivel SLSA.

Un sistema real requiere que las identidades de fuente y artefacto se verifiquen contra política independiente: emisor permitido, referencia de repositorio, build type, materiales esperados, identidad de firmante, subject concreto y requisitos de aislamiento; si una comprobación no se puede realizar, no asumir aprobación. Evaluar procedencia antes de promover una imagen, no después de iniciarla. La firma asegura autenticidad e integridad bajo la confianza en su clave; no garantiza calidad de código o ausencia de vulnerabilidades.

**Práctica:** verifica la declaración local y cambia un campo. Distingue consistencia verificada de autenticidad bloqueada. En el integrador P10 permanece BLOQUEADO porque falta una plataforma/atestación externa autenticada: es una decisión pedagógica deliberada. Referencias R290, R267 y módulo 12.
