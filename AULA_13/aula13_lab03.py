"""Exercicio 3 - Exploracao versus explotacao dos operadores geneticos."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from pymoo.algorithms.moo.nsga2 import NSGA2
from pymoo.core.problem import ElementwiseProblem
from pymoo.optimize import minimize
from pymoo.operators.crossover.sbx import SBX
from pymoo.operators.mutation.pm import PM


class BenchmarkTradeoffProblem(ElementwiseProblem):
    def __init__(self):
        super().__init__(
            n_var=2,
            n_obj=2,
            xl=np.array([0.1, 0.1]),
            xu=np.array([10.0, 10.0]),
        )

    def _evaluate(self, x, out, *args, **kwargs):
        f1 = x[0] ** 2 + x[1]
        f2 = (10.0 / x[0]) + (5.0 / x[1])
        out["F"] = [f1, f2]


def executar():
    problem = BenchmarkTradeoffProblem()
    alg_exploracao = NSGA2(
        pop_size=30,
        crossover=SBX(prob=0.9, eta=5),
        mutation=PM(prob=0.5, eta=5),
    )
    alg_explotacao = NSGA2(
        pop_size=30,
        crossover=SBX(prob=0.9, eta=30),
        mutation=PM(prob=0.05, eta=30),
    )
    res_a = minimize(problem, alg_exploracao, ("n_gen", 20), seed=42, verbose=False)
    res_b = minimize(problem, alg_explotacao, ("n_gen", 20), seed=42, verbose=False)

    figura, eixo = plt.subplots(figsize=(8, 5))
    eixo.scatter(
        res_a.F[:, 0], res_a.F[:, 1],
        color="orange", label="Config A: Alta Exploracao (eta=5)",
        alpha=0.8, s=60,
    )
    eixo.scatter(
        res_b.F[:, 0], res_b.F[:, 1],
        color="navy", marker="x",
        label="Config B: Alta Explotacao (eta=30)", s=60,
    )
    eixo.set(
        title="Exercicio 3 - Efeito dos Parametros SBX/PM em 20 Geracoes",
        xlabel="Objetivo 1 [Minimizar]",
        ylabel="Objetivo 2 [Minimizar]",
    )
    eixo.legend()
    eixo.grid(True, linestyle="--", alpha=0.5)
    figura.tight_layout()
    figura.savefig("AULA_13/exercicio_3_operadores.png", dpi=180, bbox_inches="tight")
    plt.close(figura)


if __name__ == "__main__":
    executar()
