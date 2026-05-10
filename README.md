# Valorant Analytics Pipeline

Projeto pessoal criado visando a pratica de ETL consumindo dados de uma api de um jogo.

## Objetivo

Construir um pipeline ETL simples para coletar, tratar, armazenar e analisar dados de agentes, mapas e armas do Valorant.

## Arquitetura

API Valorant → JSON bruto → Python/Pandas → CSV tratado → PostgreSQL → SQL Analytics

## Tecnologias

- Python
- Requests
- Pandas
- PostgreSQL
- SQLAlchemy
- SQL
- pgAdmin

## Dados Utilizados

Fonte: https://valorant-api.com

Endpoints consumidos:

- `/agents`
- `/maps`
- `/weapons`

## Etapas Do Projeto

1. Extração dos dados da API.
2. Salvamento dos JSONs brutos em `data/raw`.
3. Transformação dos dados com pandas.
4. Salvamento dos CSVs tratados em `data/processed`.
5. Criação das tabelas no PostgreSQL.
6. Carga dos dados no banco.
7. Consultas SQL para análise.

## Consultas Analíticas

Exemplos de perguntas respondidas:

- Quantos agentes existem por função?
- Quantos agentes são jogáveis?
- Quais mapas estão disponíveis?
- Quantas armas existem por categoria?
- Quais armas possuem custo no shop?

## Como Executar

```bash
python -m venv .venv
pip install -r requirements.txt
python src/extract.py
python src/transform.py
python src/load.py