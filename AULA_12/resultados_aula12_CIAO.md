# Aula 12 — Otimização multiobjetivo e NSGA-II

**Disciplina:** CIAO_ECO_2026  
**Atividade:** AC-4 — Sprint 1  
**Tema:** Fronteira de Pareto e otimização multiobjetivo com `pymoo`

**Alunos:** Kinsley Chinda Amadi (RA 97399) e Eduardo Lima (RA 105764)

## Objetivo e método

Os sete exercícios modelam objetivos que competem entre si. Em vez de escolher
uma única resposta, o NSGA-II retorna um conjunto de soluções não dominadas:
melhorar um objetivo de uma solução da fronteira exige piorar pelo menos outro.
As imagens registram as aproximações das fronteiras encontradas pelo algoritmo.

As execuções foram feitas com Python 3.14.2 e `pymoo` 0.6.2. Nos exercícios
com população e gerações definidas no roteiro, mantive esses parâmetros; nos
demais, escolhi configurações fixas. Também fixei sementes para tornar todas
as execuções reproduzíveis. As variáveis foram mantidas reais, conforme o esqueleto do
`pymoo`; por isso, valores que representam quantidades (por exemplo, analistas
ou robôs) podem ser fracionários nesta modelagem contínua. Um sistema de
produção que exija unidades inteiras deve usar operadores inteiros e reavaliar
as soluções.

## Exercício 1 — Compra de servidores cloud

**Variável:** vCPUs no intervalo `[1, 32]`.  
**Objetivos minimizados:** `custo = 15 × vCPUs` e
`latência = 300 / vCPUs`.  
**Configuração:** população 20, 30 gerações, semente 1.

Foram encontradas 20 soluções não dominadas. Nos extremos retornados, uma
configuração com 1 vCPU custa R$ 15 e tem latência de 300 ms; uma configuração
com aproximadamente 32 vCPUs custa R$ 480 e tem latência de 9,375 ms. O gráfico
mostra o trade-off: aumentar a capacidade reduz a latência, mas aumenta o custo.

![Fronteira de Pareto do exercício 1](exercicio_1_cloud.png)

## Exercício 2 — Triagem de incidentes SOC

**Variáveis:** analistas `[1, 50]` e regimentos `[1, 10]`.  
**Objetivos minimizados:** `custo = 100 × analistas + 50 × regimentos` e
`tempo = 200 / analistas + 50 / regimentos`.  
**Configuração:** população 30, 40 gerações, semente 2.

Foram encontradas 30 soluções não dominadas. O extremo de menor custo usa
aproximadamente 1 analista e 1 regimento, com custo R$ 150 e resposta de
250 minutos. No extremo de maior investimento, aproximadamente 50 analistas e
10 regimentos resultam em custo de R$ 5.499,86 e resposta de 9,00 minutos.
Como o problema foi executado com variáveis reais, as quantidades observadas
não são necessariamente inteiras.

![Fronteira de Pareto do exercício 2](exercicio_2_soc.png)

## Exercício 3 — Logística de drones

**Variáveis:** velocidade `[10, 80]` e carga `[1, 5]`.  
**Objetivos minimizados:** `tempo = 1000 / velocidade`,
`custo = 0,1 × velocidade² + 50 × carga` e
`CO₂ = 1,5 × velocidade / carga`.  
**Configuração:** população 40, 50 gerações, semente 42.

Foram encontradas 40 soluções não dominadas. A solução mais rápida retornada
tem velocidade 80, carga aproximada de 1,2404, tempo de 12,5, custo de 702,02
e CO₂ de 96,74. No outro extremo de tempo, velocidade 10 e carga aproximada de
4,9665 resultam em tempo 100, custo 258,32 e CO₂ 3,02. A figura exibe os três
objetivos simultaneamente.

![Fronteira de Pareto 3D do exercício 3](exercicio_3_drones.png)

## Exercício 4 — Portfólio de investimentos

**Variáveis:** percentuais de renda fixa e ações, ambos entre `[0, 100]`.  
**Objetivos:** maximizar o retorno `0,08 × renda fixa + 0,18 × ações` e
minimizar o risco `0,02 × renda fixa + 0,25 × ações`. Como o `pymoo` minimiza,
o primeiro objetivo foi representado pelo retorno com sinal negativo.

O enunciado menciona uma restrição de investimento, mas não fornece seu limite.
Para torná-la operacional sem ultrapassar 100% do capital, adotei
`renda fixa + ações ≤ 100`. Essa suposição está implementada como `G ≤ 0`.
Configuração: população 40, 50 gerações, semente 4.

Foram encontradas 40 soluções não dominadas. O ponto de menor risco tem
alocação praticamente nula, retorno aproximado de 0,0002 e risco de 0,0001.
No extremo de maior risco retornado, a alocação é aproximadamente 14,03% em
renda fixa e 84,32% em ações, com retorno de 16,30 e risco de 21,36, nas
unidades definidas pelas fórmulas do exercício. A fronteira evidencia que a
busca por retorno maior vem acompanhada de aumento de risco.

![Fronteira risco-retorno do exercício 4](exercicio_4_portfolio.png)

## Exercício 5 — Trade-off de modelos de machine learning

**Variáveis:** profundidade `[1, 30]` e estimadores `[10, 200]`.  
**Objetivos minimizados:** `erro = 0,5 / (profundidade × log10(estimadores))` e
`latência = 0,2 × profundidade + 0,5 × estimadores`.  
**Configuração:** população 30, 40 gerações, semente 7.

Foram encontradas 30 soluções não dominadas. O menor erro observado foi
aproximadamente 0,0072, com profundidade 29,9991 e 199,8961 estimadores,
resultando em latência de 105,95 ms. No extremo de menor latência, o erro foi
0,4963, com latência de 5,20 ms. Os objetivos são funções didáticas fornecidas
no roteiro; o exercício não treinou nem mediu um modelo real.

![Fronteira erro-latência do exercício 5](exercicio_5_modelos_ml.png)

## Exercício 6 — Bateria de veículo elétrico com restrição

**Variáveis:** potência `[10, 150]` kW e temperatura `[15, 45]` °C.  
**Objetivos minimizados:** `tempo = 3000 / potência` e
`desgaste = potência^1,5 × (temperatura / 20)`.  
**Restrição:** `desgaste - 1500 ≤ 0`.  
**Configuração:** população 40, 60 gerações, semente 6.

O NSGA-II retornou 40 soluções não dominadas viáveis. A tabela abaixo contém
todas as soluções viáveis retornadas. Em todas, o desgaste respeita o limite de
1500 unidades. Aumentar a potência reduz o tempo de recarga, mas eleva o
desgaste.

| Potência (kW) | Temperatura (°C) | Recarga (min) | Desgaste |
|---:|---:|---:|---:|
| 150,0000 | 15,0000 | 20,0000 | 1377,8387 |
| 10,0009 | 15,0000 | 299,9726 | 23,7203 |
| 13,7191 | 15,0095 | 218,6730 | 38,1352 |
| 98,6575 | 15,0022 | 30,4082 | 735,0531 |
| 106,1055 | 15,0020 | 28,2738 | 819,8317 |
| 91,5622 | 15,0002 | 32,7646 | 657,1146 |
| 116,2772 | 15,0002 | 25,8004 | 940,3895 |
| 21,3818 | 15,0564 | 140,3065 | 74,4317 |
| 29,1191 | 15,8924 | 103,0253 | 124,8610 |
| 11,1517 | 15,0004 | 269,0176 | 27,9308 |
| 10,2717 | 15,0004 | 292,0641 | 24,6910 |
| 15,0126 | 15,0001 | 199,8316 | 43,6265 |
| 78,6220 | 15,0018 | 38,1573 | 522,9113 |
| 35,7165 | 15,0112 | 83,9948 | 160,2096 |
| 50,5788 | 15,0002 | 59,3134 | 269,7860 |
| 142,7177 | 15,0004 | 21,0205 | 1278,7644 |
| 61,7487 | 15,0033 | 48,5840 | 363,9981 |
| 135,9505 | 15,0001 | 22,0668 | 1188,8704 |
| 12,0255 | 15,0159 | 249,4700 | 31,3095 |
| 121,3939 | 15,0090 | 24,7129 | 1003,7315 |
| 19,6898 | 15,2493 | 152,3629 | 66,6165 |
| 86,1138 | 15,0138 | 34,8376 | 599,8856 |
| 64,4585 | 15,0087 | 46,5416 | 388,3583 |
| 11,2559 | 15,0601 | 266,5272 | 28,4360 |
| 74,0836 | 15,8924 | 40,4948 | 506,6920 |
| 32,5306 | 15,0294 | 92,2210 | 139,4279 |
| 104,6533 | 15,0020 | 28,6661 | 803,0586 |
| 142,2044 | 15,0161 | 21,0964 | 1273,2011 |
| 12,8084 | 15,0000 | 234,2214 | 34,3798 |
| 44,6656 | 15,3659 | 67,1657 | 229,3442 |
| 130,3011 | 15,0425 | 23,0236 | 1118,6981 |
| 23,4615 | 15,0004 | 127,8693 | 85,2323 |
| 40,5123 | 15,0001 | 74,0516 | 193,3952 |
| 69,3855 | 15,6269 | 43,2367 | 451,5920 |
| 55,9630 | 15,0119 | 53,6068 | 314,2362 |
| 68,5525 | 15,4690 | 43,7621 | 439,0015 |
| 125,1269 | 15,0182 | 23,9757 | 1051,0304 |
| 16,1978 | 15,0016 | 185,2101 | 48,8980 |
| 26,7116 | 15,0003 | 112,3107 | 103,5428 |
| 16,9558 | 15,0876 | 176,9302 | 52,6708 |

![Fronteira viável do exercício 6](exercicio_6_bateria.png)

## Exercício 7 — Dimensionamento da frota de robôs

O problema foi implementado do zero em
[`frota_robos_problem.py`](frota_robos_problem.py), com `FrotaRobosProblem`
herdando de `ElementwiseProblem`.

**Variáveis:** robôs `[5, 50]` e velocidade `[1, 4]` m/s.  
**Objetivos minimizados:** `custo = 25 × robôs + 8 × velocidade²` (R$ mil) e
`tempo = 120 / robôs + 40 / velocidade` (min).  
**Restrição:** `robôs × velocidade^1,5 - 120 ≤ 0`.  
**Configuração prescrita:** população 40, 60 gerações, semente 42.

Foram encontradas 40 soluções não dominadas. Para apresentar os três trade-offs
solicitados, selecionei o menor custo, o menor tempo e a solução mais próxima
do ponto ideal após normalizar os dois objetivos:

| Alternativa | Robôs | Velocidade (m/s) | Custo (R$ mil) | Ciclo (min) | Consumo |
|---|---:|---:|---:|---:|---:|
| Menor custo | 5,0000 | 1,0013 | 133,0203 | 63,9494 | 5,0095 |
| Menor tempo | 16,8190 | 3,7052 | 530,3029 | 17,9304 | 119,9550 |
| Intermediária | 6,8819 | 2,8084 | 235,1451 | 31,6800 | 32,3891 |

As três alternativas são viáveis, pois o consumo não ultrapassa 120 unidades.
A opção intermediária equilibra os objetivos da fronteira; a escolha final
depende da prioridade operacional e do orçamento.

![Fronteira de Pareto do exercício 7](exercicio_7_frota_robos.png)

## Conclusão

Os sete experimentos mostram que o NSGA-II produz conjuntos de alternativas,
em vez de decidir sozinho qual objetivo deve prevalecer. Na nuvem e no SOC, o
investimento maior reduz latência ou tempo de resposta; nos drones e no ajuste
de modelos, as soluções distribuem compromissos entre três objetivos ou entre
erro e latência. Nos exercícios de portfólio, bateria e frota, as restrições
delimitam as alternativas viáveis. A Fronteira de Pareto permite então escolher
uma solução coerente com as prioridades do cenário.

## Como reproduzir

Na raiz do repositório, crie o ambiente, instale as dependências e execute:

```bash
python3 -m venv AULA_12/.venv
AULA_12/.venv/bin/python -m pip install -r AULA_12/requirements.txt
AULA_12/.venv/bin/python AULA_12/executar_aula12.py
```

O script recria os sete PNGs e imprime os resultados dos exercícios. As versões
instaladas estão registradas em [`requirements.txt`](requirements.txt).
