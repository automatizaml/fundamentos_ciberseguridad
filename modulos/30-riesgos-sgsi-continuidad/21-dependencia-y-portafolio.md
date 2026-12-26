# 21 · Dependencia, correlación, causas comunes y agregación de cartera

**Competencia:** modelar pérdidas de servicios que comparten infraestructura y evitar suma de percentiles.

Firmatraza y Deepquery ficticios pueden compartir proveedor, DNS, administrador o proveedor de correo. Cuando se interrumpe el proveedor, pueden caer simultáneamente. Agregar pérdidas como si sus distribuciones fueran independientes subestima concentración. No obstante, una falla compartida no significa que todos los costos se dupliquen: la asesoría o trabajo de recuperación común debe contabilizarse una vez desde perspectiva consolidada.

## Ejemplo Bernoulli

Servicios A y B tienen pérdidas 10 M cada uno, probabilidad marginal 0,1. Independientes, P(ambos)=0,01 y P(uno o ambos)=0,19. Si falla causa común con probabilidad 0,1 y ambos dependen totalmente, P(ambos)=0,1 y P(uno o ambos)=0,1. En ambos casos E[L]=2 M. La cola cambia: probabilidad de perder 20 M es diez veces mayor en causa común. La independencia puede dar más años con alguna pérdida, pero menos años de pérdidas juntas.

~~~mermaid
flowchart TD
 P[Proveedor / identidad compartida] --> A[Servicio documental]
 P --> B[Servicio IA]
 A --> LA[Pérdida de A]
 B --> LB[Pérdida de B]
 P --> LC[Costo común una vez]
 LA --> T[Pérdida consolidada]
 LB --> T
 LC --> T
~~~

## Modelo condicional

Define C~Bernoulli(q). Si C=1, ambos servicios sufren evento; si C=0, A y B fallan independientemente con probabilidad r. Para fijar marginal p con q≤p, r=(p−q)/(1−q). Entonces P(ambos)=q+(1−q)r². Con p=0,1 q=0,06, r≈0,04255; ambos≈0,0617. Permite variar dependencia sin cambiar marginal. En escenarios más complejos se usan variables latentes, correlaciones de frecuencia/severidad y cópulas; correlación lineal por sí sola no describe dependencia de colas. Una matriz de correlación arbitraria puede no ser semidefinida positiva. No usar cópulas sin datos y validación.

## Agregar al ERM

Normaliza horizonte, moneda, perspectiva y categorías. Mapea riesgos a objetivos empresariales, identifica solapamientos y factores compartidos, simula escenarios coherentes. Los riesgos no monetarios se reportan por restricciones separadas. La decisión de consolidación conserva trazabilidad individual; una reducción de cartera no puede ocultar un riesgo crítico.

**Práctica:** [dependencia](laboratorios/L13-dependencia.md), compara q=0, 0,06, 0,1 con misma p. Calcula P(L>15 M) y ES95. Luego documenta un costo común hipotético y dónde se asignaría, sin duplicarlo. Fuente: [NIST IR 8286C Rev. 1](referencia/fuentes.md#r921).
