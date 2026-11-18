"""Exercicio 5 - Tomada de decisao automatica com PseudoWeights."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from pymoo.algorithms.moo.nsga2 import NSGA2
from pymoo.core.problem import ElementwiseProblem
from pymoo.mcdm.pseudo_weights import PseudoWeights
from pymoo.optimize import minimize


class CloudDatabaseProblem(ElementwiseProblem):
    def __init__(self):
        super().__init__(
            n_var=2,
            n_obj=2,
            xl=np.array([4.0, 100.0]),
            xu=np.array([128.0, 5000.0]),
        )

    def _evaluate(self, x, out, *args, **kwargs):
        ram, iops = x[0], x[1]
        f1_custo_hora = (ram * 0.45) + (iops * 0.008)
        f2_tempo_query = (200.0 / ram) + (15000.0 / iops)
        out["F"] = [f1_custo_hora, f2_tempo_query]


def executar():
    res = minimize(
        CloudDatabaseProblem(),
        NSGA2(pop_size=40),
        ("n_gen", 50),
        seed=42,
        verbose=False,
    )

    pesos = np.array([0.30, 0.70])
    indice_escolhido = PseudoWeights(pesos).do(res.F)
    melhor_x = res.X[indice_escolhido]
    melhor_f = res.F[indice_escolhido]

    print("Decisao Recomendada (Pesos 30% Custo / 70% Performance):")
    print(f"-> Configuracao: {melhor_x[0]:.1f} GB RAM | {melhor_x[1]:.0f} IOPS")
    print(f"-> Resultado: US$ {melhor_f[0]:.2f}/h | Tempo de Query: {melhor_f[1]:.2f} ms")

    figura, eixo = plt.subplots(figsize=(8, 5))
    eixo.scatter(
        res.F[:, 0], res.F[:, 1],
        color="lightgray", edgecolor="gray",
        label="Outras Solucoes de Pareto",
    )
    eixo.scatter(
        melhor_f[0], melhor_f[1],
        color="red", s=150, marker="*",
        label="Solucao Escolhida (MCDM)",
    )
    eixo.set(
        title="Exercicio 5 - Selecao Automatica na Fronteira de Pareto",
        xlabel="Custo por Hora (US$) [Minimizar]",
        ylabel="Tempo de Query (ms) [Minimizar]",
    )
    eixo.legend()
    eixo.grid(True, linestyle="--", alpha=0.5)
    figura.tight_layout()
    figura.savefig("AULA_13/exercicio_5_mcdm.png", dpi=180, bbox_inches="tight")
    plt.close(figura)


if __name__ == "__main__":
    executar()
