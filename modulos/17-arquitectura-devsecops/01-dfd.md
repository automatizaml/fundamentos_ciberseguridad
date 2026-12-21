# 17.01 — Arquitectura web y diagramas de flujo de datos

[Índice](README.md) · [Laboratorio A](laboratorios/A-dfd.md)

**Objetivo:** describir límites de confianza y transformaciones de datos antes de elegir controles. Prerrequisitos: módulos 05–08, 11, 13–16.

## Pensar en servicios y no solo en pantallas

Un SaaS representa un sistema de procesos, identidades, redes, almacenamientos y rutas de cambio. Al abrir un documento, el navegador no accede directamente a la tabla. Solicita un recurso al borde; una aplicación web puede renderizar contenido o llamar una API; ésta evalúa identidad y permisos, consulta una base y serializa una respuesta. Un cambio de arquitectura puede mover un dato del servidor al navegador sin modificar aparentemente la pantalla. Si solo inspeccionamos el frontend, perdemos esa transformación.

Para un portal documental ficticio modelamos un stack conceptual: navegador, gateway Nginx, frontend Next.js o BFF (backend for frontend), API FastAPI, PostgreSQL, cola y worker. El plano de entrega incluye repositorio, CI, registro de artefactos y liberación. Son roles conceptuales, no servicios desplegados.

```mermaid
flowchart LR
    subgraph externa
      B[Navegador]
    end
    subgraph borde
      E[Gateway]
    end
    subgraph app
      W[Web o BFF]
      A[API]
      X[Worker]
    end
    subgraph datos
      D[(Base)]
      Q[(Cola)]
    end
    B -->|F01| E -->|F02| W -->|F03| A
    A -->|F04| D
    A -->|F05| Q -->|F06| X -->|F07| D
    subgraph desarrollo
      R[Repositorio]
    end
    subgraph build
      C[CI]
    end
    subgraph artefactos
      G[Registro]
    end
    subgraph operacion
      L[Liberación]
    end
    R -->|F08| C -->|F09| G -->|F10| L
```

El diagrama contiene 11 nodos y diez flujos de iniciación/transferencia principal. Nueve cruzan alguna frontera. F03 permanece en la zona app, pero une dos procesos distintos; compartir zona no implica igualdad de privilegios. En una arquitectura real conviene añadir flujos de respuesta, DNS, administración, observabilidad, identidad, respaldos, proveedor de pagos, correo y terceros. El grafo de aula no pretende inventariar esos caminos. Una frontera se dibuja cuando cambia el nivel de confianza, privilegio, responsabilidad o administración; no necesariamente cuando cambia una IP.

## Registro estructurado

dfd.py asigna identificadores estables a nodos y flujos: origen, destino, dato y canal lógico. Valida duplicados, referencias inexistentes y tipos de nodo. Identifica cruces por igualdad de zonas; no analiza paquetes ni verifica firewall. Un canal etiquetado como https representa una intención, no una sesión TLS probada. Para cada flujo se requiere después precisar protocolo, iniciador, identidad de servicio, datos, política, control y prueba. Una tabla de flujos es la base de revisión al añadir una dependencia.

## Planos diferentes

El dato de un usuario no debería otorgar privilegios de build. El repositorio y CI cambian lo que ejecutará la plataforma, mientras que el plano de datos atiende peticiones. Mezclar credenciales, red o almacenamiento de ambos aumenta el impacto de una falla. Modelar por separado aunque todos los procesos estén en un único VPS. La capacidad de operar sobre artefactos es un activo crítico incluso si no contiene documentos de clientes.

**Actividad:** representa una variante con servicio de extracción documental dentro de app y almacenamiento vectorial separado. Identifica nuevas fronteras, datos derivados y quién puede iniciar cada flujo. No lo despliegues. Referencias R273–R275.
