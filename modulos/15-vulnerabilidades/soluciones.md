# Soluciones comentadas y rúbrica

[Volver al módulo](README.md) · [Evaluación](evaluacion.md)

1. **10:** desigualdad T>=2, 0<=L<=32, L=T-2 (4); casos A frontera válida/truncada (2); mismo tenant, rol y propietario si corresponde (2); denegación de T2 aun con rol de equipo (2).
2. **10:** estado reservado/publicado/rechazado no es estado de parche (3); conflicto de fuente y corte (3); CWE por raíz sustentada y no síntoma (4).
3. **12:** orden numérico y prerelease (3); metadata igual en precedencia no identidad (1); epoch y revisión nativa dpkg (2); parche retroportado requiere aviso distribucional (2); SBOM parcial no implica ausencia (2); rango semiabierto final y condición None (2).
4. **8:** identidad de producto/build (2); autoridad, evidencia y justificación (2); antigüedad fuera de ventana (2); investigando no prueba no afectado (2).
5. **16:** ISS .914816 (3), impacto 5.87311872 (3), explotabilidad 3.887042775 (3), base 9.8 y redondeo (2), temporal 9.1 y ambiental 7.8 con doble redondeo (3), vectores de referencia 6.4 y 3.1 (2).
6. **12:** AT/UI y VC/VI/VA, SC/SI/SA (3); orden, nomenclatura B/BT/BE/BTE (2); clase 001211 para vector ejemplo (3); defaults de E y requisitos como hipótesis (2); tabla+interpolación oficial, score local None (2).
7. **12:** p y percentil distintos (2); TP=2 FP=1 TN=4 FN=1 (3); cobertura 2/3, precisión 2/3, esfuerzo 3/8 (3); Brier .214125 y esperanza 2.18 no probabilidad de al menos un evento (2); KEV fresco/completo vs desconocido (2).
8. **10:** clave compuesta y duplicados (3); conflicto no arbitraje (2); LAB-0001 P1 por KEV sim, LAB-0002 P1 por contexto (3); desconocido VALIDAR, falta señal no degradar (2).
9. **6:** cambio autorizado, build, rollback, versión, runtime, regresión y alcance (3); universo 4, 1 sin ficha, 2 abiertos vencidos, 1 cerrado en plazo, 1 excepción (3).
10. **4:** cuatro casos, dos P1, un VALIDAR sin score y un P3 (2); límites, evidencia, dueño y acción próxima (2).

El vector de CVSS 4.0 no recibe un número del parser: no darlo por calculado. Las puntuaciones y señales de aula no representan vulnerabilidades publicadas ni infraestructura actual. Ver [registro de pruebas](registro-pruebas.md).
