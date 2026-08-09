# Datathon - Passos Mágicos

## Sobre o projeto

Projeto desenvolvido para análise dos dados da Associação Passos Mágicos, com o objetivo de identificar padrões relacionados ao desempenho, engajamento e risco de defasagem dos alunos.

## Objetivo

Analisar os indicadores educacionais disponíveis e identificar fatores associados à situação acadêmica dos alunos, buscando gerar insights que possam apoiar o acompanhamento e a tomada de decisão.

## Dados

A análise utiliza a base de dados disponibilizada para o Datathon, contendo informações dos alunos e indicadores educacionais referentes aos anos analisados.

Entre os principais indicadores utilizados estão:

- IDA — Indicador de Desempenho Acadêmico
- IEG — Indicador de Engajamento
- IPV — Indicador Psicossocial
- IPS — Indicador Psicopedagógico
- INDE — Índice de Desenvolvimento Educacional

## Metodologia

O projeto contempla:

1. Exploração e compreensão da base de dados;
2. Tratamento e preparação dos dados;
3. Análise descritiva dos indicadores;
4. Análise das relações entre os indicadores;
5. Comparações entre diferentes perfis de alunos;
6. Identificação de padrões relacionados à defasagem;
7. Geração de insights para acompanhamento dos alunos.

## Principais insights

### 1. O risco de defasagem é multidimensional

Os resultados indicam que a situação acadêmica dos alunos não deve ser avaliada a partir de um único indicador.

Em 2024, alunos com IDA alto e IEG alto apresentaram INDE médio de **8,55**, enquanto aqueles com IDA baixo e IEG baixo apresentaram INDE médio de **6,82**.

### 2. O engajamento aparece como um importante sinal de acompanhamento

O IEG apresentou associação positiva com o IDA nos três anos analisados, com correlações de:

- **0,564 em 2022**
- **0,461 em 2023**
- **0,538 em 2024**

Também foi observada associação entre IEG e IPV, com correlação de **0,515 em 2023** e **0,441 em 2024**.

### 3. A relação entre IPS e defasagem não é linear

A análise dos indicadores mostra que a relação entre os fatores associados à trajetória educacional dos alunos não deve ser interpretada de forma isolada ou necessariamente linear.

## Estrutura do projeto

```text
├── app/          # Aplicação
├── data/         # Bases de dados
├── models/       # Modelos
├── notebooks/    # Análises exploratórias
├── src/          # Código-fonte
├── .gitignore
└── README.md
