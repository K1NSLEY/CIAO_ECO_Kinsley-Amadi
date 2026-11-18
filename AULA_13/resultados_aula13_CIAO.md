# Aula 13 — operadores evolutivos

**Disciplina:** CIAO_ECO_2026  
**Atividade:** AC-4, Sprint 2  
**Alunos:** Kinsley Chinda Amadi (RA 97399) e Eduardo Lima (RA 105764)

## Variáveis contínuas x inteiras

No exercício 1 e nos outros problemas com `vtype=int`, deu para ver que o
NSGA-II não pode simplesmente trabalhar com partes de servidores, pods,
réplicas ou pessoas. Quando usamos `IntegerRandomSampling`, a população já
começa com valores inteiros. No `SBX` e no `PM`, também usei o
`RoundingRepair`, para evitar que o cruzamento ou a mutação criem valores
fracionários fora da representação do problema.

Sem esses operadores, as soluções podem aparecer como 2,4 servidores ou 7,3
analistas. Nesse caso seria necessário arredondar depois, mas isso poderia
mudar a qualidade da solução. Com amostragem e reparo inteiros, a fronteira
fica formada por combinações possíveis de fato.

## Exercício 4 — hipervolume

O ponto de referência usado foi `[400.0, 600.0]`. Os valores encontrados foram:

| Gerações | Hipervolume |
|---:|---:|
| 10 | 226626.704773 |
| 80 | 226715.937783 |

O teste com 80 gerações teve hipervolume um pouco maior. Isso indica uma
fronteira melhor ou pelo menos tão boa quanto a encontrada após 10 gerações.

## Exercício 6 — escala hospitalar escolhida

No exercício 6 usei os operadores inteiros e filtrei as soluções pela restrição
`f2_espera <= 25.0` antes da escolha pelo MCDM. Usei os pesos `[0.40, 0.60]`,
dando mais importância ao tempo de espera.

| Medicos | Enfermeiros | Custo (R$) | Tempo de espera (min) |
|---:|---:|---:|---:|
| 17 | 32 | 34800.00 | 18.09 |

Essa foi a alternativa selecionada pelo `PseudoWeights`. Ela respeita o SLA,
pois o tempo calculado é 18,09 minutos.

## Execução

Os scripts foram executados a partir da raiz do repositório com:

```bash
AULA_12/.venv/bin/python -m pip install -r AULA_13/requirements.txt
AULA_12/.venv/bin/python AULA_13/aula13_lab01.py
AULA_12/.venv/bin/python AULA_13/aula13_lab02.py
AULA_12/.venv/bin/python AULA_13/aula13_lab03.py
AULA_12/.venv/bin/python AULA_13/aula13_lab04.py
AULA_12/.venv/bin/python AULA_13/aula13_lab05.py
AULA_12/.venv/bin/python AULA_13/aula13_lab06.py
```
