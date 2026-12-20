"""Muestreo sin reemplazo: probabilidad exacta de observar cero defectos."""
from math import comb
from fractions import Fraction
import random


def prob_omitir(N, D, n):
    if any(type(i) is not int for i in (N, D, n)) or not (N > 0 and 0 <= D <= N and 0 <= n <= N):
        raise ValueError("población inválida")
    return Fraction(comb(N-D, n), comb(N, n)) if n <= N-D else Fraction(0)


def n_minimo(N, D, alfa):
    alfa = Fraction(alfa)
    if not 0 < alfa < 1:
        raise ValueError("alfa inválido")
    prob_omitir(N, D, 0)
    if D == 0:
        return None
    hi, lo = N, 0
    while lo < hi:
        mid = (lo+hi)//2
        if prob_omitir(N, D, mid) <= alfa:
            hi = mid
        else:
            lo = mid+1
    return lo


def muestra(ids, n, semilla=130):
    if len(set(ids)) != len(ids):
        raise ValueError("marco duplicado")
    # Semilla de aula para repetibilidad; no seleccionar adversarios.
    return sorted(random.Random(semilla).sample(sorted(ids), n))


def demo():
    n = n_minimo(100, 5, Fraction(1, 20))
    return n, float(prob_omitir(100, 5, n)), muestra(["A1", "A2", "A3", "A4"], 2)


if __name__ == "__main__":
    print(demo())
