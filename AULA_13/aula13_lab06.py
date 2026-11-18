"""Exercicio 6 - Otimizacao inteira, restricao e MCDM hospitalar."""

import numpy as np
from pymoo.algorithms.moo.nsga2 import NSGA2
from pymoo.core.problem import ElementwiseProblem
from pymoo.mcdm.pseudo_weights import PseudoWeights
from pymoo.optimize import minimize
from pymoo.operators.crossover.sbx import SBX
from pymoo.operators.mutation.pm import PM
from pymoo.operators.repair.rounding import RoundingRepair
from pymoo.operators.sampling.rnd import IntegerRandomSampling


class EscalaHospitalarProblem(ElementwiseProblem):
    def __init__(self):
        super().__init__(
            n_var=2,
            n_obj=2,
            n_ieq_constr=1,
            xl=np.array([2, 4]),
            xu=np.array([20, 40]),
            vtype=int,
        )

    def _evaluate(self, x, out, *args, **kwargs):
        medicos, enfermeiros = x[0], x[1]
        f1_custo = (medicos * 1200.0) + (enfermeiros * 450.0)
        f2_espera = (180.0 / medicos) + (240.0 / enfermeiros)
        g1 = f2_espera - 25.0
        out["F"] = [f1_custo, f2_espera]
        out["G"] = [g1]


def executar():
    algorithm = NSGA2(
        pop_size=40,
        sampling=IntegerRandomSampling(),
        crossover=SBX(prob=0.9, eta=15, vtype=float, repair=RoundingRepair()),
        mutation=PM(prob=0.2, eta=20, vtype=float, repair=RoundingRepair()),
        eliminate_duplicates=True,
    )
    res = minimize(
        EscalaHospitalarProblem(),
        algorithm,
        termination=("n_gen", 50),
        seed=42,
        verbose=False,
    )

    viavel = (res.G[:, 0] <= 1e-8)
    X_viavel = np.atleast_2d(res.X[viavel])
    F_viavel = np.atleast_2d(res.F[viavel])
    if len(F_viavel) == 0:
        raise RuntimeError("Nenhuma escala hospitalar viavel foi encontrada.")

    pesos = np.array([0.40, 0.60])
    indice_escolhido = PseudoWeights(pesos).do(F_viavel)
    medicos, enfermeiros = X_viavel[indice_escolhido]
    custo, espera = F_viavel[indice_escolhido]

    print("Decisao Recomendada (Pesos 40% Custo / 60% Tempo):")
    print(f"-> Medicos: {int(round(medicos))}")
    print(f"-> Enfermeiros: {int(round(enfermeiros))}")
    print(f"-> Custo: R$ {custo:.2f}")
    print(f"-> Tempo de espera: {espera:.2f} min")

    if espera > 25.0:
        raise RuntimeError("A solucao escolhida viola o SLA de espera de 25 minutos.")


if __name__ == "__main__":
    executar()
