"""Problema de dimensionamento de frota de robôs com NSGA-II."""

import numpy as np
from pymoo.algorithms.moo.nsga2 import NSGA2
from pymoo.core.problem import ElementwiseProblem
from pymoo.optimize import minimize


class FrotaRobosProblem(ElementwiseProblem):
    """Minimiza custo e tempo de ciclo respeitando o limite de consumo."""

    def __init__(self):
        super().__init__(
            n_var=2,
            n_obj=2,
            n_ieq_constr=1,
            xl=np.array([5.0, 1.0]),
            xu=np.array([50.0, 4.0]),
        )

    def _evaluate(self, x, out, *args, **kwargs):
        robos, velocidade = x
        custo = robos * 25.0 + velocidade**2 * 8.0
        tempo = 120.0 / robos + 40.0 / velocidade
        consumo = robos * velocidade**1.5

        out["F"] = [custo, tempo]
        out["G"] = [consumo - 120.0]


def executar_frota():
    """Executa a configuração prescrita e retorna as soluções de Pareto."""
    resultado = minimize(
        FrotaRobosProblem(),
        NSGA2(pop_size=40),
        termination=("n_gen", 60),
        seed=42,
        verbose=False,
    )
    if resultado.X is None or resultado.F is None:
        raise RuntimeError("NSGA-II não encontrou soluções viáveis para a frota.")
    return np.atleast_2d(resultado.X), np.atleast_2d(resultado.F)
