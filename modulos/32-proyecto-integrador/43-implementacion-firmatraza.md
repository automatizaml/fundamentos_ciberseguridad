# 43 · Arquitectura de referencia para gestor documental y firma

Para un SaaS de contratos, diseño sugerido: tenant por organización, usuario/actor por rol y ámbito, documento+version_id inmutable, solicitud de firma vinculada a actor y versión, challenge ligado al propósito, acto explícito, evidencia, entrega asincrónica, permiso de fiscalización y control de retención. Separar estado administrativo de estado de firma y entrega (pendiente, aceptada, completada, fallo); evitar un estado «firmado» por mera visita de enlace.

El modelo LAB32 implementa sólo texto, intención simulada, CAS, idempotencia y auditoría. Para PDF real: bytes originales, render verificado, hash, version object, evidencia del proceso y verificador de expediente. Magic link/OTP al mismo correo no son automáticamente factores independientes; diseño móvil reanuda estado en servidor, vincula challenge, consume una vez, no firma por GET, solicita intención explícita. FES/FEA y formalidades no se deciden por digest.

Entrega por outbox y worker: validar versión final, destinatario autorizado, correo personal cuando aplica, remisión automática conforme requisitos laborales, gestionar rebote y ruta alternativa. No guardar OTP ni enlace completo en logs. Para firma masiva, manifiesto congelado y poder por doc, condiciones de todo o nada/resultado parcial explícitas. El acceso fiscalizador debe limitarse al empleador y alcance autorizado.

Revisar [módulo 31](../31-legislacion-privacidad/README.md) y [guía negocio](anexos/K-arquitecturas-negocio.md). Ninguna validación de Firmatraza real, ni certificación de DT o legalidad de un flujo real.
