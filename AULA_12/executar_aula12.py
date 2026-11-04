"""Executa os exercícios 1 a 6 e gera os gráficos da Aula 12."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from pymoo.algorithms.moo.nsga2 import NSGA2
from pymoo.core.problem import ElementwiseProblem
from pymoo.optimize import minimize

from frota_robos_problem import executar_frota


OUTPUT_DIR = Path(__file__).resolve().parent


def salvar_grafico(figura, nome):
    figura.tight_layout()
    figura.savefig(OUTPUT_DIR / nome, dpi=180, bbox_inches="tight")
    plt.close(figura)


def otimizar(problema, tamanho_populacao, geracoes, seed):
    resultado = minimize(
        problema,
        NSGA2(pop_size=tamanho_populacao),
        termination=("n_gen", geracoes),
        seed=seed,
        verbose=False,
    )
    if resultado.X is None or resultado.F is None:
        raise RuntimeError(f"NSGA-II não encontrou soluções para {problema.__class__.__name__}.")
    return np.atleast_2d(resultado.X), np.atleast_2d(resultado.F)


def plotar_pareto(f, titulo, xlabel, ylabel, nome, cor):
    figura, eixo = plt.subplots(figsize=(7, 4.5))
    eixo.scatter(f[:, 0], f[:, 1], color=cor, s=35, edgecolor="white", linewidth=0.5)
    eixo.set(title=titulo, xlabel=xlabel, ylabel=ylabel)
    eixo.grid(True, alpha=0.3)
    salvar_grafico(figura, nome)


class CloudProblem(ElementwiseProblem):
    def __init__(self):
        super().__init__(n_var=1, n_obj=2, xl=np.array([1.0]), xu=np.array([32.0]))

    def _evaluate(self, x, out, *args, **kwargs):
        vcpus = x[0]
        out["F"] = [vcpus * 15.0, 300.0 / vcpus]


class SOCAllocationProblem(ElementwiseProblem):
    def __init__(self):
        super().__init__(
            n_var=2,
            n_obj=2,
            xl=np.array([1.0, 1.0]),
            xu=np.array([50.0, 10.0]),
        )

    def _evaluate(self, x, out, *args, **kwargs):
        analistas, regimentos = x
        out["F"] = [
            100.0 * analistas + 50.0 * regimentos,
            200.0 / analistas + 50.0 / regimentos,
        ]


class DroneProblem(ElementwiseProblem):
    def __init__(self):
        super().__init__(
            n_var=2,
            n_obj=3,
            xl=np.array([10.0, 1.0]),
            xu=np.array([80.0, 5.0]),
        )

    def _evaluate(self, x, out, *args, **kwargs):
        velocidade, carga = x
        out["F"] = [
            1000.0 / velocidade,
            velocidade**2 * 0.1 + carga * 50.0,
            velocidade * 1.5 / carga,
        ]


class PortfolioProblem(ElementwiseProblem):
    def __init__(self):
        super().__init__(
            n_var=2,
            n_obj=2,
            n_ieq_constr=1,
            xl=np.array([0.0, 0.0]),
            xu=np.array([100.0, 100.0]),
        )

    def _evaluate(self, x, out, *args, **kwargs):
        renda_fixa, acoes = x
        retorno = renda_fixa * 0.08 + acoes * 0.18
        risco = renda_fixa * 0.02 + acoes * 0.25
        out["F"] = [-retorno, risco]
        out["G"] = [renda_fixa + acoes - 100.0]


class MLTuningProblem(ElementwiseProblem):
    def __init__(self):
        super().__init__(
            n_var=2,
            n_obj=2,
            xl=np.array([1.0, 10.0]),
            xu=np.array([30.0, 200.0]),
        )

    def _evaluate(self, x, out, *args, **kwargs):
        profundidade, estimadores = x
        out["F"] = [
            0.5 / (profundidade * np.log10(estimadores)),
            profundidade * 0.2 + estimadores * 0.5,
        ]


class EVBatteryProblem(ElementwiseProblem):
    def __init__(self):
        super().__init__(
            n_var=2,
            n_obj=2,
            n_ieq_constr=1,
            xl=np.array([10.0, 15.0]),
            xu=np.array([150.0, 45.0]),
        )

    def _evaluate(self, x, out, *args, **kwargs):
        potencia, temperatura = x
        desgaste = potencia**1.5 * (temperatura / 20.0)
        out["F"] = [3000.0 / potencia, desgaste]
        out["G"] = [desgaste - 1500.0]


def imprimir_resumo(nome, x, f):
    ordem = np.argsort(f[:, 0])
    primeiro = ordem[0]
    ultimo = ordem[-1]
    print(f"\n{nome}: {len(f)} soluções não dominadas")
    print(f"  menor objetivo 1: X={np.round(x[primeiro], 4)} F={np.round(f[primeiro], 4)}")
    print(f"  maior objetivo 1: X={np.round(x[ultimo], 4)} F={np.round(f[ultimo], 4)}")


def executar():
    x1, f1 = otimizar(CloudProblem(), 20, 30, 1)
    plotar_pareto(
        f1, "Exercício 1 — Fronteira de Pareto: Cloud",
        "Custo (R$) [minimizar]", "Latência (ms) [minimizar]",
        "exercicio_1_cloud.png", "royalblue",
    )
    imprimir_resumo("Exercício 1 — Cloud", x1, f1)

    x2, f2 = otimizar(SOCAllocationProblem(), 30, 40, 2)
    plotar_pareto(
        f2, "Exercício 2 — Triagem de incidentes SOC",
        "Custo (R$) [minimizar]", "Tempo de resposta (min) [minimizar]",
        "exercicio_2_soc.png", "darkorange",
    )
    imprimir_resumo("Exercício 2 — SOC", x2, f2)

    x3, f3 = otimizar(DroneProblem(), 40, 50, 42)
    figura = plt.figure(figsize=(7, 5.5))
    eixo = figura.add_subplot(111, projection="3d")
    eixo.scatter(f3[:, 0], f3[:, 1], f3[:, 2], color="seagreen", s=32)
    eixo.set(
        xlabel="Tempo (min) [minimizar]",
        ylabel="Custo [minimizar]",
        zlabel="CO2 [minimizar]",
        title="Exercício 3 — Fronteira de Pareto 3D: Drones",
    )
    salvar_grafico(figura, "exercicio_3_drones.png")
    imprimir_resumo("Exercício 3 — Drones", x3, f3)

    x4, f4 = otimizar(PortfolioProblem(), 40, 50, 4)
    retorno = -f4[:, 0]
    figura, eixo = plt.subplots(figsize=(7, 4.5))
    eixo.scatter(f4[:, 1], retorno, color="teal", s=35, edgecolor="white", linewidth=0.5)
    eixo.set(
        title="Exercício 4 — Portfólio: risco vs. retorno",
        xlabel="Risco [minimizar]",
        ylabel="Retorno esperado [maximizar]",
    )
    eixo.grid(True, alpha=0.3)
    salvar_grafico(figura, "exercicio_4_portfolio.png")
    imprimir_resumo("Exercício 4 — Portfólio (risco, retorno real)", x4, np.column_stack((f4[:, 1], retorno)))

    x5, f5 = otimizar(MLTuningProblem(), 30, 40, 7)
    plotar_pareto(
        f5, "Exercício 5 — Erro vs. tempo de inferência",
        "Erro [minimizar]", "Tempo de resposta (ms) [minimizar]",
        "exercicio_5_modelos_ml.png", "purple",
    )
    imprimir_resumo("Exercício 5 — Modelos de ML", x5, f5)

    x6, f6 = otimizar(EVBatteryProblem(), 40, 60, 6)
    desgaste = f6[:, 1]
    viaveis = desgaste <= 1500.0 + 1e-8
    x6, f6 = x6[viaveis], f6[viaveis]
    if len(f6) == 0:
        raise RuntimeError("O Exercício 6 não retornou soluções viáveis.")
    plotar_pareto(
        f6, "Exercício 6 — Bateria: apenas soluções viáveis",
        "Tempo de recarga (min) [minimizar]", "Desgaste [minimizar]",
        "exercicio_6_bateria.png", "firebrick",
    )
    print(f"\nExercício 6 — Bateria: {len(f6)} soluções viáveis")
    print("  potência | temperatura | tempo de recarga | desgaste")
    for decisao, objetivos in zip(x6, f6):
        print(
            f"  {decisao[0]:8.4f} | {decisao[1]:11.4f} | "
            f"{objetivos[0]:16.4f} | {objetivos[1]:8.4f}"
        )

    x7, f7 = executar_frota()
    plotar_pareto(
        f7, "Exercício 7 — Frota de robôs: Fronteira de Pareto",
        "Custo (R$ mil) [minimizar]", "Tempo de ciclo (min) [minimizar]",
        "exercicio_7_frota_robos.png", "darkorange",
    )
    escalas = np.ptp(f7, axis=0)
    escalas[escalas == 0] = 1.0
    normalizado = (f7 - f7.min(axis=0)) / escalas
    intermediaria = int(np.argmin(np.linalg.norm(normalizado, axis=1)))
    indices = [
        ("menor custo", int(np.argmin(f7[:, 0]))),
        ("menor tempo", int(np.argmin(f7[:, 1]))),
        ("intermediária (mais próxima do ideal normalizado)", intermediaria),
    ]
    print(f"\nExercício 7 — Frota de robôs: {len(f7)} soluções não dominadas")
    for rotulo, indice in indices:
        print(
            f"  {rotulo}: robôs={x7[indice, 0]:.4f}, velocidade={x7[indice, 1]:.4f} m/s, "
            f"custo={f7[indice, 0]:.4f} R$ mil, tempo={f7[indice, 1]:.4f} min, "
            f"consumo={x7[indice, 0] * x7[indice, 1]**1.5:.4f}"
        )

    print(f"\nGráficos PNG salvos em: {OUTPUT_DIR}")


if __name__ == "__main__":
    executar()
