"""Exercicio 1 - Variaveis inteiras na pratica (SOC autonomo)."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from pymoo.algorithms.moo.nsga2 import NSGA2
from pymoo.core.problem import ElementwiseProblem
from pymoo.optimize import minimize
from pymoo.operators.crossover.sbx import SBX
from pymoo.operators.mutation.pm import PM
from pymoo.operators.repair.rounding import RoundingRepair
from pymoo.operators.sampling.rnd import IntegerRandomSampling


class SOCInteiroProblem(ElementwiseProblem):
    def __init__(self):
        super().__init__(
            n_var=2,
            n_obj=2,
            xl=np.array([1, 1]),
            xu=np.array([30, 15]),
            vtype=int,
        )

    def _evaluate(self, x, out, *args, **kwargs):
        pods, analistas = x[0], x[1]
        f1_latencia = (400.0 / pods) + (150.0 / analistas)
        f2_custo = (pods * 18.0) + (analistas * 45.0)
        out["F"] = [f1_latencia, f2_custo]


def executar():
    algorithm = NSGA2(
        pop_size=30,
        sampling=IntegerRandomSampling(),
        crossover=SBX(prob=0.9, eta=15, vtype=float, repair=RoundingRepair()),
        mutation=PM(prob=0.2, eta=20, vtype=float, repair=RoundingRepair()),
        eliminate_duplicates=True,
    )
    res = minimize(SOCInteiroProblem(), algorithm, termination=("n_gen", 40), seed=42, verbose=False)

    print("Amostra de 5 solucoes inteiras encontradas (Pods, Analistas):")
    for sol_x, sol_f in zip(res.X[:5], res.F[:5]):
        print(
            f"Pods: {sol_x[0]:2d} | Analistas: {sol_x[1]:2d} "
            f"=> Latencia: {sol_f[0]:6.2f}ms | Custo: R$ {sol_f[1]:6.2f}"
        )

    figura, eixo = plt.subplots(figsize=(7, 4))
    eixo.scatter(res.F[:, 0], res.F[:, 1], color="teal", s=60, edgecolor="black")
    eixo.set(
        title="Exercicio 1 - Fronteira de Pareto Discreta (Inteiros)",
        xlabel="Latencia (ms) [Minimizar]",
        ylabel="Custo (R$/h) [Minimizar]",
    )
    eixo.grid(True, linestyle="--", alpha=0.6)
    figura.tight_layout()
    figura.savefig("AULA_13/exercicio_1_inteiros.png", dpi=180, bbox_inches="tight")
    plt.close(figura)


if __name__ == "__main__":
    executar()
