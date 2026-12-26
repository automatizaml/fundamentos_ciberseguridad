# A · Catálogo de invocaciones ejecutadas

Desde raíz del módulo, Linux de aula con Python 3.12.16. No necesitan red ni privilegios. Solo consultan/transforman fixtures o simulan en memoria; no hacen cambios de infraestructura. Los comandos PYTHONPATH son Bash/POSIX; en PowerShell usar $env:PYTHONPATH = "codigo" por sesión, no ejecutado. Resultados abreviados aquí; el registro JSON contiene stdout/stderr. Cada fila es una invocación ejecutada. [Registro](../fixtures/comandos-ejecutados.json).

## A01 · Demo: Mapa de activos y riesgos

~~~bash
python3 -B codigo/demo.py trazabilidad
~~~

Salida observada:
~~~text
{
  "invalid": {
    "invalid_risks": [
      "R99"
    ],
    "unmapped_assets": [
      "A01",
      "A02",
      "A03",
      "A04"
    ]
  },
  "valid": {
    "invalid_risks": [],
    "unmapped_assets": []
  }
}
~~~

Interpretación: Mapa de activos y riesgos. No extrapolar a producción; comparar con teoría/fixture.

## A02 · Demo: Matriz ordinal y fronteras

~~~bash
python3 -B codigo/demo.py matriz
~~~

Salida observada:
~~~text
{
  "cases": [
    {
      "p_class": 1,
      "priority": "A"
    },
    {
      "p_class": 2,
      "priority": "A"
    },
    {
      "p_class": 5,
      "priority": "A"
    },
    {
      "p_class": null,
      "priority": "UNKNOWN"
    },
    {
      "p_class": 1,
      "priority": "HOLD"
    }
  ],
  "invalid": false,
  "matrix": [
    "BBBMM",
    "BBMMA",
    "BMMAA",
    "MAACC",
    "AACCC"
  ],
  "valid": true
}
~~~

Interpretación: Matriz ordinal y fronteras. No extrapolar a producción; comparar con teoría/fixture.

## A03 · Demo: Fallas independientes y causa común

~~~bash
python3 -B codigo/demo.py barreras
~~~

Salida observada:
~~~text
{
  "common": 0.069,
  "independent": 0.020000000000000004
}
~~~

Interpretación: Fallas independientes y causa común. No extrapolar a producción; comparar con teoría/fixture.

## A04 · Demo: Probabilidad y tasa

~~~bash
python3 -B codigo/demo.py frecuencia
~~~

Salida observada:
~~~text
{
  "invalid": "p=1 no tiene tasa finita",
  "lambda_p20": 0.22314355131420976,
  "p_lambda_half": 0.3934693402873666,
  "p_quarter": 0.05425839099682419
}
~~~

Interpretación: Probabilidad y tasa. No extrapolar a producción; comparar con teoría/fixture.

## A05 · Demo: Cero eventos no es cero riesgo

~~~bash
python3 -B codigo/demo.py cero-observados
~~~

Salida observada:
~~~text
{
  "binomial_100": 0.029513049607039932,
  "poisson_3yr": 0.9985774245179969,
  "poisson_half": 1.9971548490359938
}
~~~

Interpretación: Cero eventos no es cero riesgo. No extrapolar a producción; comparar con teoría/fixture.

## A06 · Demo: Actualización Beta-Binomial

~~~bash
python3 -B codigo/demo.py bayes
~~~

Salida observada:
~~~text
{
  "posterior_p_gt_10pct": 0.10941898913151242,
  "prior_2_8": {
    "a": 2,
    "b": 28,
    "mean": 0.06666666666666667,
    "sd": 0.04480143366881647
  },
  "uniform": {
    "a": 1,
    "b": 21,
    "mean": 0.045454545454545456,
    "sd": 0.04343332208663223
  }
}
~~~

Interpretación: Actualización Beta-Binomial. No extrapolar a producción; comparar con teoría/fixture.

## A07 · Demo: Componentes de pérdida CLP

~~~bash
python3 -B codigo/demo.py perdidas
~~~

Salida observada:
~~~text
{
  "external": 750000,
  "extra_labor": 432000,
  "lost_margin": 360000.0,
  "penalty": 500000,
  "total": 2042000.0
}
~~~

Interpretación: Componentes de pérdida CLP. No extrapolar a producción; comparar con teoría/fixture.

## A08 · Demo: Esperanza y varianza compuesta

~~~bash
python3 -B codigo/demo.py ale
~~~

Salida observada:
~~~text
{
  "ale": 5400000.0,
  "severity_mean": 9000000.0,
  "severity_variance": 15500000000000.0,
  "variance": 57900000000000.0
}
~~~

Interpretación: Esperanza y varianza compuesta. No extrapolar a producción; comparar con teoría/fixture.

## A09 · Demo: Familias de severidad

~~~bash
python3 -B codigo/demo.py distribuciones
~~~

Salida observada:
~~~text
{
  "discrete_mean": 7.2,
  "lognormal": {
    "mean": 8.243362936252268,
    "mu_log": 1.6094379124341003,
    "sigma_log": 0.9999704711232145
  },
  "triangle": [
    9.0,
    15.5
  ]
}
~~~

Interpretación: Familias de severidad. No extrapolar a producción; comparar con teoría/fixture.

## A10 · Demo: Simulador compuesto

~~~bash
python3 -B codigo/demo.py monte-carlo
~~~

Salida observada:
~~~text
{
  "es": 26901852.869874522,
  "exceedance": 0.05445,
  "expected": 5400000.0,
  "mean": 5338344.4629214145,
  "n": 20000,
  "pzero_theory": 0.5488116360940265,
  "seed": 30,
  "var": 20712901.1075794,
  "zero": 0.55615
}
~~~

Interpretación: Simulador compuesto. No extrapolar a producción; comparar con teoría/fixture.

## A11 · Demo: VaR y Expected Shortfall

~~~bash
python3 -B codigo/demo.py cola
~~~

Salida observada:
~~~text
{
  "es": 7.666666666666667,
  "exceedance": 0.2,
  "mean": 2.8,
  "n": 5,
  "var": 3,
  "zero": 0.4
}
~~~

Interpretación: VaR y Expected Shortfall. No extrapolar a producción; comparar con teoría/fixture.

## A12 · Demo: Error numérico y Wilson

~~~bash
python3 -B codigo/demo.py convergencia
~~~

Salida observada:
~~~text
[
  {
    "es95": 27110778.58443766,
    "mean": 5333179.218502916,
    "n": 1000,
    "p_exceed": 0.056,
    "se_mean": 243866.7246546341,
    "var95": 20735513.117148645,
    "wilson": [
      0.043374813385442,
      0.07202334814973096
    ]
  },
  {
    "es95": 26540575.373331472,
    "mean": 5284103.61800109,
    "n": 5000,
    "p_exceed": 0.052,
    "se_mean": 106320.0757863848,
    "var95": 20277796.852482215,
    "wilson": [
      0.04618252452365877,
      0.058505336419112416
    ]
   … (JSON completo en registro)
~~~

Interpretación: Error numérico y Wilson. No extrapolar a producción; comparar con teoría/fixture.

## A13 · Demo: Pérdidas de cartera con causa común

~~~bash
python3 -B codigo/demo.py dependencia
~~~

Salida observada:
~~~text
{
  "0": {
    "both": 0.010000000000000002,
    "conditional": 0.1,
    "mean": 2000000.0,
    "none": 0.81,
    "one": 0.18
  },
  "0.06": {
    "both": 0.06170212765957447,
    "conditional": 0.042553191489361715,
    "mean": 2000000.0,
    "none": 0.8617021276595744,
    "one": 0.07659574468085108
  },
  "0.1": {
    "both": 0.1,
    "conditional": 0.0,
    "mean": 2000000.0,
    "none": 0.9,
    "one": 0.0
  }
}
~~~

Interpretación: Pérdidas de cartera con causa común. No extrapolar a producción; comparar con teoría/fixture.

## A14 · Demo: Tornado y límites

~~~bash
python3 -B codigo/demo.py sensibilidad
~~~

Salida observada:
~~~text
[
  {
    "factor": "rate",
    "high": 10800000.0,
    "low": 1800000.0
  },
  {
    "factor": "severity",
    "high": 9000000.0,
    "low": 3600000.0
  }
]
~~~

Interpretación: Tornado y límites. No extrapolar a producción; comparar con teoría/fixture.

## A15 · Demo: Parámetros y predictiva

~~~bash
python3 -B codigo/demo.py incertidumbre
~~~

Salida observada:
~~~text
{
  "conditional_ale": {
    "es": 9799630.16472277,
    "exceedance": 0.015,
    "mean": 5984696.066687303,
    "n": 2000,
    "var": 9232735.092184793,
    "zero": 0.0
  },
  "predictive": {
    "es": 26100000.0,
    "exceedance": 0.147,
    "mean": 5886000.0,
    "n": 2000,
    "var": 18000000.0,
    "zero": 0.538
  }
}
~~~

Interpretación: Parámetros y predictiva. No extrapolar a producción; comparar con teoría/fixture.

## A16 · Demo: Costo y VAN hipotético

~~~bash
python3 -B codigo/demo.py tratamiento
~~~

Salida observada:
~~~text
{
  "annual_net": 2132000.0,
  "current_ale": 5400000.0,
  "npv": 2301968.4447783614,
  "target_ale": 2268000.0
}
~~~

Interpretación: Costo y VAN hipotético. No extrapolar a producción; comparar con teoría/fixture.

## A17 · Demo: Enumeración bajo restricciones

~~~bash
python3 -B codigo/demo.py cartera
~~~

Salida observada:
~~~text
{
  "infeasible": null,
  "with_constraint": {
    "benefit": 5,
    "chosen": [
      "obligatorio",
      "A"
    ],
    "cost": 5
  },
  "without_constraint": {
    "benefit": 10,
    "chosen": [
      "A",
      "B"
    ],
    "cost": 5
  }
}
~~~

Interpretación: Enumeración bajo restricciones. No extrapolar a producción; comparar con teoría/fixture.

## A18 · Demo: Deducible, cobertura y prima

~~~bash
python3 -B codigo/demo.py transferencia
~~~

Salida observada:
~~~text
{
  "loss_0": {
    "payout": 0,
    "retained_plus_premium": 300000.0
  },
  "loss_8": {
    "payout": 5000000.0,
    "retained_plus_premium": 3300000.0
  }
}
~~~

Interpretación: Deducible, cobertura y prima. No extrapolar a producción; comparar con teoría/fixture.

## A19 · Demo: Autoridad, plazo y evidencia

~~~bash
python3 -B codigo/demo.py aceptacion
~~~

Salida observada:
~~~text
{
  "eligible": {
    "reasons": [],
    "result": "CANDIDATO_A_REVISION"
  },
  "expired": {
    "reasons": [
      "vigencia"
    ],
    "result": "HOLD"
  },
  "unknown": {
    "reasons": [
      "crítico no probado"
    ],
    "result": "HOLD"
  }
}
~~~

Interpretación: Autoridad, plazo y evidencia. No extrapolar a producción; comparar con teoría/fixture.

## A20 · Demo: Versiones y transacciones SQLite

~~~bash
python3 -B codigo/demo.py ledger
~~~

Salida observada:
~~~text
{
  "conflict": "conflicto de versión",
  "events": [
    [
      "R01",
      2,
      "IDENTIFICADO",
      "EVALUADO",
      "actor_aula",
      "criterio"
    ]
  ],
  "invalid": "transición inválida",
  "risk": [
    [
      "R01",
      2,
      "EVALUADO"
    ]
  ]
}
~~~

Interpretación: Versiones y transacciones SQLite. No extrapolar a producción; comparar con teoría/fixture.

## A21 · Demo: Impacto por tramos

~~~bash
python3 -B codigo/demo.py curva-bia
~~~

Salida observada:
~~~text
{
  "at_2h": 300000.0,
  "at_8h": 2700000.0
}
~~~

Interpretación: Impacto por tramos. No extrapolar a producción; comparar con teoría/fixture.

## A22 · Demo: Medición RTO, RPO y capacidad

~~~bash
python3 -B codigo/demo.py objetivos
~~~

Salida observada:
~~~text
{
  "late": {
    "capacity": 120,
    "rpo": 10,
    "rto": 200,
    "state": "FAIL"
  },
  "pass": {
    "capacity": 120,
    "rpo": 10,
    "rto": 150,
    "state": "PASS"
  },
  "unknown": {
    "capacity": 120,
    "rpo": null,
    "rto": 150,
    "state": "UNKNOWN"
  }
}
~~~

Interpretación: Medición RTO, RPO y capacidad. No extrapolar a producción; comparar con teoría/fixture.

## A23 · Demo: Ruta crítica y dependencias

~~~bash
python3 -B codigo/demo.py grafo
~~~

Salida observada:
~~~text
{
  "finish": {
    "api": 3.0,
    "db": 2.5,
    "identidad": 1.5,
    "objetos": 2.0,
    "red": 0.5,
    "validacion": 3.5
  },
  "hours": 3.5,
  "order": [
    "red",
    "db",
    "identidad",
    "objetos",
    "api",
    "validacion"
  ],
  "path": [
    "red",
    "db",
    "api",
    "validacion"
  ],
  "serial_hours": 6.0
}
~~~

Interpretación: Ruta crítica y dependencias. No extrapolar a producción; comparar con teoría/fixture.

## A24 · Demo: Recuperación del atraso

~~~bash
python3 -B codigo/demo.py backlog
~~~

Salida observada:
~~~text
{
  "extra": {
    "clear_hours": 4.0,
    "pending": 400
  },
  "insufficient": {
    "clear_hours": null,
    "pending": 400
  },
  "intervals": [
    {
      "pending": 300,
      "processed": 200
    },
    {
      "pending": 100,
      "processed": 300
    },
    {
      "pending": 0,
      "processed": 200
    }
  ],
  "needed_4h": 200.0,
  "normal": {
    "clear_hours": 20.0,
    "pending": 400
  }
}
~~~

Interpretación: Recuperación del atraso. No extrapolar a producción; comparar con teoría/fixture.

## A25 · Demo: Filtro de alternativas de continuidad

~~~bash
python3 -B codigo/demo.py estrategias
~~~

Salida observada:
~~~text
[
  {
    "cost": 5,
    "id": "warm",
    "independent": true,
    "rpo": 0.25,
    "rto": 3
  }
]
~~~

Interpretación: Filtro de alternativas de continuidad. No extrapolar a producción; comparar con teoría/fixture.

## A26 · Demo: Consistencia DB-objetos, SQLite real

~~~bash
python3 -B codigo/demo.py restore
~~~

Salida observada:
~~~text
{
  "changed_object": {
    "integrity": "ok",
    "mismatched": [
      "B"
    ],
    "missing": [],
    "state": "FAIL"
  },
  "coherent": {
    "integrity": "ok",
    "mismatched": [],
    "missing": [],
    "state": "PASS"
  },
  "missing_object": {
    "integrity": "ok",
    "mismatched": [],
    "missing": [
      "B"
    ],
    "state": "FAIL"
  },
  "restored_rows": 2,
  "source_rows": 3
}
~~~

Interpretación: Consistencia DB-objetos, SQLite real. No extrapolar a producción; comparar con teoría/fixture.

## A27 · Demo: Gate de ejercicio y cobertura

~~~bash
python3 -B codigo/demo.py ejercicio
~~~

Salida observada:
~~~text
{
  "applicable": 5,
  "blockers": [
    "T01",
    "T02",
    "T04"
  ],
  "conclusive": 2,
  "coverage": 0.4,
  "decision": "HOLD",
  "pass_applicable": 0.2,
  "pass_conclusive": 0.5,
  "passed": 1
}
~~~

Interpretación: Gate de ejercicio y cobertura. No extrapolar a producción; comparar con teoría/fixture.

## A28 · Demo: Semáforo, frescura y denominador

~~~bash
python3 -B codigo/demo.py kri
~~~

Salida observada:
~~~text
{
  "breach": {
    "state": "BREACH",
    "value": 0.99
  },
  "na": {
    "state": "NA",
    "value": null
  },
  "ok": {
    "state": "OK",
    "value": 1.0
  },
  "unknown": {
    "state": "UNKNOWN",
    "value": null
  }
}
~~~

Interpretación: Semáforo, frescura y denominador. No extrapolar a producción; comparar con teoría/fixture.

## A29 · Demo: Indicadores separados

~~~bash
python3 -B codigo/demo.py cobertura
~~~

Salida observada:
~~~text
{
  "applicable": 100,
  "conclusive": 10,
  "coverage": 0.1,
  "pass_applicable": 0.08,
  "pass_conclusive": 0.8,
  "passed": 8
}
~~~

Interpretación: Indicadores separados. No extrapolar a producción; comparar con teoría/fixture.

## A30 · Demo: Score, cobertura y criterio obligatorio

~~~bash
python3 -B codigo/demo.py terceros
~~~

Salida observada:
~~~text
{
  "coverage": 0.6666666666666666,
  "critical": [
    "responsabilidad crítica"
  ],
  "observed_score": 0.925,
  "state": "HOLD",
  "unknown": [
    "responsabilidad crítica"
  ]
}
~~~

Interpretación: Score, cobertura y criterio obligatorio. No extrapolar a producción; comparar con teoría/fixture.

## A31 · Demo: Trazabilidad de SoA local

~~~bash
python3 -B codigo/demo.py soa
~~~

Salida observada:
~~~text
{
  "invalid_links": [],
  "unjustified_exclusion": [
    "C05"
  ],
  "unmapped": [],
  "unproven": [
    "C01",
    "C02",
    "C03",
    "C04"
  ]
}
~~~

Interpretación: Trazabilidad de SoA local. No extrapolar a producción; comparar con teoría/fixture.

## A32 · Demo: Control de versiones de registros

~~~bash
python3 -B codigo/demo.py documentos
~~~

Salida observada:
~~~text
{
  "due": [
    "P1"
  ],
  "missing_owner_or_approval": [
    "P1"
  ],
  "multiple_active": [
    "P1"
  ]
}
~~~

Interpretación: Control de versiones de registros. No extrapolar a producción; comparar con teoría/fixture.

## A33 · Demo: Estado y retest de acciones

~~~bash
python3 -B codigo/demo.py acciones
~~~

Salida observada:
~~~text
{
  "bad": "INVALID_CLOSURE",
  "overdue": "OVERDUE",
  "verified": "CLOSED_VERIFIED"
}
~~~

Interpretación: Estado y retest de acciones. No extrapolar a producción; comparar con teoría/fixture.

## A34 · Frecuencia: λ=3: probabilidad de al menos uno, no 300%.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import any_event; print(any_event(3))'
~~~

Salida observada:
~~~text
0.950212931632136
~~~

Interpretación: λ=3: probabilidad de al menos uno, no 300%.. No extrapolar a producción; comparar con teoría/fixture.

## A35 · Frecuencia: Tasa anual bajo Poisson.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import rate_for; print(rate_for(.2))'
~~~

Salida observada:
~~~text
0.22314355131420976
~~~

Interpretación: Tasa anual bajo Poisson.. No extrapolar a producción; comparar con teoría/fixture.

## A36 · Frecuencia: Probabilidad trimestral.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import any_event,rate_for; print(any_event(rate_for(.2),.25))'
~~~

Salida observada:
~~~text
0.05425839099682419
~~~

Interpretación: Probabilidad trimestral.. No extrapolar a producción; comparar con teoría/fixture.

## A37 · Frecuencia: Tasa mensual convertida al año.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import any_event; print(any_event(.2*12))'
~~~

Salida observada:
~~~text
0.9092820467105875
~~~

Interpretación: Tasa mensual convertida al año.. No extrapolar a producción; comparar con teoría/fixture.

## A38 · Incertidumbre: Límite unilateral con cero eventos y 10 años.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import zero_poisson; print(zero_poisson(10))'
~~~

Salida observada:
~~~text
0.2995732273553991
~~~

Interpretación: Límite unilateral con cero eventos y 10 años.. No extrapolar a producción; comparar con teoría/fixture.

## A39 · Incertidumbre: Cero fallos en 1000 ensayos iid.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import zero_binomial; print(zero_binomial(1000))'
~~~

Salida observada:
~~~text
0.002991249545095296
~~~

Interpretación: Cero fallos en 1000 ensayos iid.. No extrapolar a producción; comparar con teoría/fixture.

## A40 · Incertidumbre: Media posterior con dos fallas.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import beta_update; print(beta_update(1,1,20,2))'
~~~

Salida observada:
~~~text
{'a': 3, 'b': 19, 'mean': 0.13636363636363635, 'sd': 0.07155678652265483}
~~~

Interpretación: Media posterior con dos fallas.. No extrapolar a producción; comparar con teoría/fixture.

## A41 · Impacto: Margen perdido vs costos adicionales.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import cost_event; print(cost_event(8,120,.9,1500,24,18000,750000))'
~~~

Salida observada:
~~~text
{'lost_margin': 143999.99999999997, 'extra_labor': 432000, 'external': 750000, 'penalty': 0, 'total': 1326000.0}
~~~

Interpretación: Margen perdido vs costos adicionales.. No extrapolar a producción; comparar con teoría/fixture.

## A42 · Impacto: Efecto del máximo en severidad.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import triangle; print(triangle(2,5,40))'
~~~

Salida observada:
~~~text
(15.666666666666666, 74.38888888888889)
~~~

Interpretación: Efecto del máximo en severidad.. No extrapolar a producción; comparar con teoría/fixture.

## A43 · Impacto: Parámetros a partir de mediana y p95.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import lognormal_params; print(lognormal_params(5,25.9))'
~~~

Salida observada:
~~~text
{'mu_log': 1.6094379124341003, 'sigma_log': 0.9999704711232145, 'mean': 8.243362936252268}
~~~

Interpretación: Parámetros a partir de mediana y p95.. No extrapolar a producción; comparar con teoría/fixture.

## A44 · Impacto: Mezcla de pérdidas.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import discrete_mean; print(discrete_mean([(1,.7),(10,.25),(80,.05)]))'
~~~

Salida observada:
~~~text
7.2
~~~

Interpretación: Mezcla de pérdidas.. No extrapolar a producción; comparar con teoría/fixture.

## A45 · ALE: ALE y varianza CLP².

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import compound_moments; print(compound_moments(.6,9e6,15.5e12))'
~~~

Salida observada:
~~~text
{'ale': 5400000.0, 'variance': 57900000000000.0}
~~~

Interpretación: ALE y varianza CLP².. No extrapolar a producción; comparar con teoría/fixture.

## A46 · ALE: Varianza por frecuencia aunque severidad fija.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import compound_moments; print(compound_moments(.6,9e6,0))'
~~~

Salida observada:
~~~text
{'ale': 5400000.0, 'variance': 48600000000000.0}
~~~

Interpretación: Varianza por frecuencia aunque severidad fija.. No extrapolar a producción; comparar con teoría/fixture.

## A47 · Monte Carlo: Variación por seed.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import simulate,tail; print(tail(simulate(.6,2e6,5e6,20e6,20000,31)))'
~~~

Salida observada:
~~~text
{'n': 20000, 'mean': 5447222.492135293, 'var': 20757613.21601124, 'es': 27049223.46749291, 'exceedance': 0.0549, 'zero': 0.54605}
~~~

Interpretación: Variación por seed.. No extrapolar a producción; comparar con teoría/fixture.

## A48 · Monte Carlo: Simulación objetivo de tratamiento.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import simulate,tail; print(tail(simulate(.36,1.4e6,3.5e6,14e6,20000,30),.95,20e6))'
~~~

Salida observada:
~~~text
{'n': 20000, 'mean': 2254123.960901066, 'var': 10976062.705590669, 'es': 14393648.173198752, 'exceedance': 0.00385, 'zero': 0.69775}
~~~

Interpretación: Simulación objetivo de tratamiento.. No extrapolar a producción; comparar con teoría/fixture.

## A49 · Monte Carlo: Todos ceros.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import simulate,tail; print(tail(simulate(0,2,5,20,100,30)))'
~~~

Salida observada:
~~~text
{'n': 100, 'mean': 0.0, 'var': 0, 'es': 0.0, 'exceedance': 0.0, 'zero': 1.0}
~~~

Interpretación: Todos ceros.. No extrapolar a producción; comparar con teoría/fixture.

## A50 · Cola: VaR/ES con frontera exacta.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import tail; print(tail([0,0,1,3,10],.8,3))'
~~~

Salida observada:
~~~text
{'n': 5, 'mean': 2.8, 'var': 3, 'es': 10.0, 'exceedance': 0.2, 'zero': 0.4}
~~~

Interpretación: VaR/ES con frontera exacta.. No extrapolar a producción; comparar con teoría/fixture.

## A51 · Cola: Masa de cola fraccional.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import tail; print(tail([0,0,1,3,10],.9,3))'
~~~

Salida observada:
~~~text
{'n': 5, 'mean': 2.8, 'var': 10, 'es': 10.0, 'exceedance': 0.2, 'zero': 0.4}
~~~

Interpretación: Masa de cola fraccional.. No extrapolar a producción; comparar con teoría/fixture.

## A52 · Cola: Intervalo numérico de excedencia.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import wilson; print(wilson(1089,20000))'
~~~

Salida observada:
~~~text
[0.05139003546491438, 0.05768108786468045]
~~~

Interpretación: Intervalo numérico de excedencia.. No extrapolar a producción; comparar con teoría/fixture.

## A53 · Dependencia: Causa común, misma marginal.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import dependence; print(dependence(.1,.08))'
~~~

Salida observada:
~~~text
{'conditional': 0.02173913043478261, 'none': 0.8804347826086957, 'one': 0.03913043478260869, 'both': 0.08043478260869566, 'mean': 2000000.0}
~~~

Interpretación: Causa común, misma marginal.. No extrapolar a producción; comparar con teoría/fixture.

## A54 · Dependencia: Barreras con 20% de causa común.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import common_failure; print(common_failure(.1,.2,.2))'
~~~

Salida observada:
~~~text
0.21600000000000003
~~~

Interpretación: Barreras con 20% de causa común.. No extrapolar a producción; comparar con teoría/fixture.

## A55 · Sensibilidad: Nueva amplitud de rangos.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import sensitivity; print(sensitivity(.6,9e6,(.2,1.2),(2e6,25e6)))'
~~~

Salida observada:
~~~text
[{'factor': 'severity', 'low': 1200000.0, 'high': 15000000.0}, {'factor': 'rate', 'low': 1800000.0, 'high': 10800000.0}]
~~~

Interpretación: Nueva amplitud de rangos.. No extrapolar a producción; comparar con teoría/fixture.

## A56 · Tratamiento: Costo anual más alto.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import treatment; print(treatment(.6,9e6,.4,.3,2e6,3e6,3,.1))'
~~~

Salida observada:
~~~text
{'current_ale': 5400000.0, 'target_ale': 2268000.0, 'annual_net': 1132000.0, 'npv': -184883.54620586056}
~~~

Interpretación: Costo anual más alto.. No extrapolar a producción; comparar con teoría/fixture.

## A57 · Transferencia: Pérdida por encima de cobertura.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from cuantitativo import transfer; print(transfer(15e6,1e6,5e6,.3e6))'
~~~

Salida observada:
~~~text
{'payout': 5000000.0, 'retained_plus_premium': 10300000.0}
~~~

Interpretación: Pérdida por encima de cobertura.. No extrapolar a producción; comparar con teoría/fixture.

## A58 · Continuidad: Impacto acumulado a 4h.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from continuidad import bia_curve; print(bia_curve(4,[(1,100000),(4,200000),(24,500000)]))'
~~~

Salida observada:
~~~text
700000.0
~~~

Interpretación: Impacto acumulado a 4h.. No extrapolar a producción; comparar con teoría/fixture.

## A59 · Continuidad: FAIL por RPO.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from continuidad import objectives; print(objectives(600,570,750,120,180,15,100,"PASS"))'
~~~

Salida observada:
~~~text
{'rto': 150, 'rpo': 30, 'capacity': 120, 'state': 'FAIL'}
~~~

Interpretación: FAIL por RPO.. No extrapolar a producción; comparar con teoría/fixture.

## A60 · Continuidad: Capacidad menor que llegada.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from continuidad import backlog; print(backlog(100,90,4))'
~~~

Salida observada:
~~~text
{'pending': 400, 'clear_hours': None}
~~~

Interpretación: Capacidad menor que llegada.. No extrapolar a producción; comparar con teoría/fixture.

## A61 · Continuidad: Capacidad necesaria para dos horas.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from continuidad import capacity_needed; print(capacity_needed(400,100,2))'
~~~

Salida observada:
~~~text
300.0
~~~

Interpretación: Capacidad necesaria para dos horas.. No extrapolar a producción; comparar con teoría/fixture.

## A62 · Continuidad: Tiempo mínimo transferencia de 120 GiB a 30 MiB/s.

~~~bash
PYTHONPATH=codigo python3 -B -c 'print(120*1024/30/60)'
~~~

Salida observada:
~~~text
68.26666666666667
~~~

Interpretación: Tiempo mínimo transferencia de 120 GiB a 30 MiB/s.. No extrapolar a producción; comparar con teoría/fixture.

## A63 · Gobierno: Fronteras ordinales.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from gobierno import probability_class; print([probability_class(x) for x in [0,.0099,.01,.05,.2,.5,1,None]])'
~~~

Salida observada:
~~~text
[1, 1, 2, 3, 4, 5, 5, None]
~~~

Interpretación: Fronteras ordinales.. No extrapolar a producción; comparar con teoría/fixture.

## A64 · Gobierno: Solo cuando NA está justificado.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from gobierno import coverage; print(coverage(["PASS"]*8+["FAIL"]*2+["NA"]*90))'
~~~

Salida observada:
~~~text
{'applicable': 10, 'conclusive': 10, 'passed': 8, 'coverage': 1.0, 'pass_applicable': 0.8, 'pass_conclusive': 0.8}
~~~

Interpretación: Solo cuando NA está justificado.. No extrapolar a producción; comparar con teoría/fixture.

## A65 · Gobierno: Población vacía: NA.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from gobierno import kri; print(kri(0,0,.95,"min","2026-12-26","2026-12-26",7))'
~~~

Salida observada:
~~~text
{'value': None, 'state': 'NA'}
~~~

Interpretación: Población vacía: NA.. No extrapolar a producción; comparar con teoría/fixture.

## A66 · Gobierno: Falta evidencia: UNKNOWN.

~~~bash
PYTHONPATH=codigo python3 -B -c 'from gobierno import kri; print(kri(None,None,.95,"min","2026-12-26","2026-12-26",7))'
~~~

Salida observada:
~~~text
{'value': None, 'state': 'UNKNOWN'}
~~~

Interpretación: Falta evidencia: UNKNOWN.. No extrapolar a producción; comparar con teoría/fixture.

## A67 · Consultas: Bloqueos del expediente observado.

~~~bash
PYTHONPATH=codigo python3 -B -c 'import json; from pathlib import Path; x=json.loads(Path("fixtures/integrador-resultado.json").read_text()); print(x["blockers"])'
~~~

Salida observada:
~~~text
['criterios críticos o no verificados', 'continuidad no demostrada', 'proveedor pendiente', 'SoA local incompleta', 'límite cuantitativo requiere revisión']
~~~

Interpretación: Bloqueos del expediente observado.. No extrapolar a producción; comparar con teoría/fixture.

## A68 · Consultas: Riesgos críticos hipotéticos.

~~~bash
PYTHONPATH=codigo python3 -B -c 'import json; from pathlib import Path; x=json.loads(Path("fixtures/caso.json").read_text()); print([r["id"] for r in x["risks"] if r["critical"]])'
~~~

Salida observada:
~~~text
['R01', 'R02', 'R04']
~~~

Interpretación: Riesgos críticos hipotéticos.. No extrapolar a producción; comparar con teoría/fixture.

## A69 · Consultas: Leer CSV UTF-8 de aula.

~~~bash
PYTHONPATH=codigo python3 -B -c 'import csv; print(list(csv.DictReader(open("plantillas/04-riesgos.csv",encoding="utf8"),delimiter=";")))'
~~~

Salida observada:
~~~text
[{'id': 'R01', 'objetivo': 'Separación', 'causa': 'Error asociación', 'evento': 'Acceso cruzado', 'consecuencia': 'Exposición', 'horizonte': '12 meses', 'unidad': 'evento', 'inherente': 'Desconocido', 'actual': 'UNKNOWN', 'objetivo_riesgo': 'Sin acceso indebido', 'incertidumbre': 'No probado', 'dueno': 'Dueño documental', 'estado': 'Evaluado', 'revision': '2027-01-05'}]
~~~

Interpretación: Leer CSV UTF-8 de aula.. No extrapolar a producción; comparar con teoría/fixture.

## A70 · Consultas: Filas por plantilla.

~~~bash
PYTHONPATH=codigo python3 -B -c 'import csv; from pathlib import Path; print([(p.name,len(list(csv.reader(p.open(encoding="utf8"),delimiter=";")))) for p in sorted(Path("plantillas").glob("*.csv"))])'
~~~

Salida observada:
~~~text
[('01-alcance.csv', 2), ('02-raci.csv', 2), ('03-activos.csv', 2), ('04-riesgos.csv', 2), ('05-modelo-cuantitativo.csv', 2), ('06-tratamiento.csv', 2), ('07-aceptacion.csv', 2), ('08-bia.csv', 2), ('09-dependencias.csv', 2), ('10-runbook.csv', 2), ('11-ejercicio.csv', 2), ('12-decisiones-crisis.csv', 2), ('13-kri.csv', 2), ('14-terceros.csv', 2), ('15-soa.csv', 2), ('16-mapeo.csv', 2), ('17-documentos.csv', 2), ('18-cambios.csv', 2), ('19-revision-direccion.csv', 2), ('20-acciones.csv', 2)]
~~~

Interpretación: Filas por plantilla.. No extrapolar a producción; comparar con teoría/fixture.

## A71 · Consultas: Huella del fixture, no autoría.

~~~bash
PYTHONPATH=codigo python3 -B -c 'import hashlib; from pathlib import Path; print(hashlib.sha256(Path("fixtures/caso.json").read_bytes()).hexdigest())'
~~~

Salida observada:
~~~text
8d739073bc0fbb041a1363dc495501dbde5fa930deb3e579a95526f291ee9b83
~~~

Interpretación: Huella del fixture, no autoría.. No extrapolar a producción; comparar con teoría/fixture.

## A72 · Consultas: Versión del motor realmente usado.

~~~bash
PYTHONPATH=codigo python3 -B -c 'import sqlite3; print(sqlite3.sqlite_version)'
~~~

Salida observada:
~~~text
3.55.0
~~~

Interpretación: Versión del motor realmente usado.. No extrapolar a producción; comparar con teoría/fixture.

## A73 · Consultas: Versión de Python.

~~~bash
PYTHONPATH=codigo python3 -B -c 'import platform; print(platform.python_version())'
~~~

Salida observada:
~~~text
3.12.16
~~~

Interpretación: Versión de Python.. No extrapolar a producción; comparar con teoría/fixture.

## A74 · CLI: Versión intérprete

~~~bash
python3 --version
~~~

Salida observada:
~~~text
Python 3.12.16
~~~

Interpretación: Versión intérprete. No extrapolar a producción; comparar con teoría/fixture.

## A75 · CLI: Opciones válidas

~~~bash
python3 -B codigo/demo.py --help
~~~

Salida observada:
~~~text
usage: demo.py [-h]
               {trazabilidad,matriz,barreras,frecuencia,cero-observados,bayes,perdidas,ale,distribuciones,monte-carlo,cola,convergencia,dependencia,sensibilidad,incertidumbre,tratamiento,cartera,transferencia,aceptacion,ledger,curva-bia,objetivos,grafo,backlog,estrategias,restore,ejercicio,kri,cobertura,terceros,soa,documentos,acciones,all}

33 prácticas distintas; JSON reproducible. Ejecutar desde cualquier
directorio.

positional arguments:
  {trazabilidad,matriz,barreras,f … (JSON completo en registro)
~~~

Interpretación: Opciones válidas. No extrapolar a producción; comparar con teoría/fixture.

## A76 · CLI: Repetición conjunta de 33 demos

~~~bash
python3 -B codigo/demo.py all
~~~

Salida observada:
~~~text
{
  "acciones": {
    "bad": "INVALID_CLOSURE",
    "overdue": "OVERDUE",
    "verified": "CLOSED_VERIFIED"
  },
  "aceptacion": {
    "eligible": {
      "reasons": [],
      "result": "CANDIDATO_A_REVISION"
    },
    "expired": {
      "reasons": [
        "vigencia"
      ],
      "result": "HOLD"
    },
    "unknown": {
      "reasons": [
        "crítico no probado"
      ],
      "result": "HOLD"
    }
  },
  "ale": {
    "ale": 5400000.0,
    "severity_mean": 9000000.0,
    "severity_var … (JSON completo en registro)
~~~

Interpretación: Repetición conjunta de 33 demos. No extrapolar a producción; comparar con teoría/fixture.

## A77 · CLI: Expediente de caso de aula

~~~bash
python3 -B codigo/integrador.py
~~~

Salida observada:
~~~text
{
  "label": "EMPRESA DE AULA — datos completamente hipotéticos",
  "loss": {
    "n": 20000,
    "mean": 5338344.4629214145,
    "var": 20712901.1075794,
    "es": 26901852.869874522,
    "exceedance": 0.05445,
    "zero": 0.55615,
    "expected": 5400000.0,
    "pzero_theory": 0.5488116360940265,
    "seed": 30,
    "wilson_mc": [
      0.05139003546491438,
      0.05768108786468045
    ],
    "limit": 0.05,
    "status": "BREACH_MODEL"
  },
  "treatment": {
    "current_ale": 5400000.0,
    " … (JSON completo en registro)
~~~

Interpretación: Expediente de caso de aula. No extrapolar a producción; comparar con teoría/fixture.

## A78 · CLI: Gate local vs staging

~~~bash
python3 -B codigo/gate.py
~~~

Salida observada:
~~~text
{
  "local": 33,
  "pending": 38,
  "failed": 0,
  "total": 71,
  "decision": "PENDIENTE",
  "rows": [
    {
      "id": "trazabilidad",
      "state": "PASA_LOCAL"
    },
    {
      "id": "matriz",
      "state": "PASA_LOCAL"
    },
    {
      "id": "barreras",
      "state": "PASA_LOCAL"
    },
    {
      "id": "frecuencia",
      "state": "PASA_LOCAL"
    },
    {
      "id": "cero-observados",
      "state": "PASA_LOCAL"
    },
    {
      "id": "bayes",
      "state": "PASA_LOCAL"
    }, … (JSON completo en registro)
~~~

Interpretación: Gate local vs staging. No extrapolar a producción; comparar con teoría/fixture.

## A79 · CLI: Suite completa

~~~bash
python3 -B -m unittest discover -s tests -v
~~~

Salida observada:
~~~text
test_backlog (test_modelos.Continuity.test_backlog) ... ok
test_backlog_insufficient (test_modelos.Continuity.test_backlog_insufficient) ... ok
test_capacity (test_modelos.Continuity.test_capacity) ... ok
test_case_trace (test_modelos.Continuity.test_case_trace) ... ok
test_curve_2 (test_modelos.Continuity.test_curve_2) ... ok
test_curve_8 (test_modelos.Continuity.test_curve_8) ... ok
test_curve_invalid (test_modelos.Continuity.test_curve_invalid) ... ok
test_curve_order (test_modelos.Continuity … (JSON completo en registro)
~~~

Interpretación: Suite completa. No extrapolar a producción; comparar con teoría/fixture.

## A80 · CLI: Sintaxis del fixture JSON

~~~bash
python3 -B -m json.tool fixtures/caso.json
~~~

Salida observada:
~~~text
{
    "label": "EMPRESA DE AULA \u2014 datos completamente hipot\u00e9ticos",
    "as_of": "2026-12-26",
    "horizon_years": 1,
    "currency": "CLP",
    "loss_model": {
        "rate": 0.6,
        "a": 2000000,
        "m": 5000000,
        "b": 20000000,
        "n": 20000,
        "seed": 30,
        "threshold": 20000000,
        "limit": 0.05
    },
    "treatment": {
        "reduce_rate": 0.4,
        "reduce_severity": 0.3,
        "annual_cost": 1000000,
        "initial": 3000000,
  … (JSON completo en registro)
~~~

Interpretación: Sintaxis del fixture JSON. No extrapolar a producción; comparar con teoría/fixture.

## A81 · CLI: Sintaxis del resultado JSON

~~~bash
python3 -B -m json.tool fixtures/integrador-resultado.json
~~~

Salida observada:
~~~text
{
    "label": "EMPRESA DE AULA \u2014 datos completamente hipot\u00e9ticos",
    "loss": {
        "n": 20000,
        "mean": 5338344.4629214145,
        "var": 20712901.1075794,
        "es": 26901852.869874522,
        "exceedance": 0.05445,
        "zero": 0.55615,
        "expected": 5400000.0,
        "pzero_theory": 0.5488116360940265,
        "seed": 30,
        "wilson_mc": [
            0.05139003546491438,
            0.05768108786468045
        ],
        "limit": 0.05,
        "sta … (JSON completo en registro)
~~~

Interpretación: Sintaxis del resultado JSON. No extrapolar a producción; comparar con teoría/fixture.

## A82 · CLI: Sintaxis del gate

~~~bash
python3 -B -m json.tool fixtures/gate-resultado.json
~~~

Salida observada:
~~~text
{
    "local": 33,
    "pending": 38,
    "failed": 0,
    "total": 71,
    "decision": "PENDIENTE",
    "rows": [
        {
            "id": "trazabilidad",
            "state": "PASA_LOCAL"
        },
        {
            "id": "matriz",
            "state": "PASA_LOCAL"
        },
        {
            "id": "barreras",
            "state": "PASA_LOCAL"
        },
        {
            "id": "frecuencia",
            "state": "PASA_LOCAL"
        },
        {
            "id": "cero-observa … (JSON completo en registro)
~~~

Interpretación: Sintaxis del gate. No extrapolar a producción; comparar con teoría/fixture.
