# Soluciones y criterios de corrección

[Índice](README.md) · [Evaluación](evaluacion.md)

1. **A/B:** cruzan F01, F02, F04, F05, F06, F07, F08, F09 y F10. F03 cruza procesos de la misma zona; la autorización sigue siendo necesaria. La clasificación es techo, no permiso; finalidad vista y tenant diferente devuelven tupla vacía.
2. **C/D:** T04 es información de otro ámbito en F04; el requisito debe exigir aislamiento y prueba positiva/negativa de almacenamiento real. Impacto 3 y plausibilidad 3: CRITICO en esta escala; posterior 3/1 MEDIO sólo cuando existe evidencia PASA; con BLOQUEADO queda NO_VERIFICADO. No son probabilidades estadísticas.
3. **E:** diez requisitos; cinco PASA, tres NO_EJECUTADO y dos BLOQUEADO en el integrador. 50% de cobertura comprobada por el modelo, no cobertura del software productivo. Mantener los diez en denominador y revisar P01/P03/P05 y P04/P10.
4. **F–H:** origen no admitido produce None; CORS no autentica. El salto directo no produce contexto confiable; el DTO público contiene id y estado, no los campos privados. Probar conjuntos de claves y condición de rechazo, no sólo texto visual.
5. **I–K:** crear la tarea requiere identidad activa, recurso y ámbito autorizados, y la validación debe repetirse al consumir. La política de red exige sólo aristas previstas. HTTP propio: tres peticiones fijas con estados 200, 200 y 404; no se prueba navegador, CORS, TLS ni infraestructura real.
6. **L–O:** baseline y CI son declaraciones; AST reconoce únicamente reglas del programa, SCA compara avisos ficticios y SBOM reproduce inventario de aula. Si base de avisos no es completa, no se concede crédito por lista vacía.
7. **P–R:** SHA-256 de ZIP exacto: 0fd44e625e3b6773eaef11ac1ee5c0fee8c416af7122cea5355a6bdbe6c01163 (1049 bytes). Repeticiones locales coinciden. Declarar builder y materiales no autentica al builder. Control de procedencia BLOQUEADO; revisión del plan CI es offline.
8. **S–U:** 8 de 10 checks PASA, trazabilidad PENDIENTE y procedencia BLOQUEADO. Gate PENDIENTE; candidato con digest diferente ARTEFACTO_DISTINTO. Muestra 10/0 errores no es suficiente para continuar; el fallo de aislamiento obliga a DETENER. Compatibilidad y recuperación verificadas son previas al canary. No hay despliegue ejecutado.

Consultar los laboratorios para pasos y oráculos exactos. Una solución diferente es válida si preserva los límites, los estados y evidencia equivalente, sin afirmar haber probado un sistema real.
