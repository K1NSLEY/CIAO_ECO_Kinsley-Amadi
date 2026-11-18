"""Exercicio 2 - Dimensionamento inteiro de cluster Kubernetes."""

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


class KubernetesClusterProblem(ElementwiseProblem):
    def __init__(self):
        super().__init__(
            n_var=2,
            n_obj=2,
            xl=np.array([2, 1]),
            xu=np.array([40, 12]),
            vtype=int,
        )

    def _evaluate(self, x, out, *args, **kwargs):
        replicas, nodes = x[0], x[1]
        f1_tempo = (600.0 / replicas) + (200.0 / nodes)
        f2_custo = (replicas * 12.0) + (nodes * 85.0)
        out["F"] = [f1_tempo, f2_custo]


def executar():
    algorithm = NSGA2(
        pop_size=25,
        sampling=IntegerRandomSampling(),
        crossover=SBX(prob=0.9, eta=15, vtype=float, repair=RoundingRepair()),
        mutation=PM(prob=0.2, eta=20, vtype=float, repair=RoundingRepair()),
        eliminate_duplicates=True,
    )
    res = minimize(KubernetesClusterProblem(), algorithm, termination=("n_gen", 35), seed=10, verbose=False)

    print("Solucoes inteiras encontradas:")
    for sol_x, sol_f in zip(res.X, res.F):
        print(
            f"Replicas: {sol_x[0]:2d} | Workers: {sol_x[1]:2d} "
            f"=> Tempo: {sol_f[0]:7.2f}ms | Custo: US$ {sol_f[1]:7.2f}"
        )

    figura, eixo = plt.subplots(figsize=(7, 4))
    eixo.scatter(res.F[:, 0], res.F[:, 1], color="royalblue", s=60, edgecolor="black")
    eixo.set(
        title="Exercicio 2 - Dimensionamento inteiro do cluster",
        xlabel="Tempo de resposta (ms) [Minimizar]",
        ylabel="Custo mensal (USD) [Minimizar]",
    )
    eixo.grid(True, linestyle="--", alpha=0.6)
    figura.tight_layout()
    figura.savefig("AULA_13/exercicio_2_kubernetes.png", dpi=180, bbox_inches="tight")
    plt.close(figura)


if __name__ == "__main__":
    executar()
