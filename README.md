# Populando Bancos de Dados Postgres e MongoDB com Docker e Python

Este repositório foi criado com o objetivo de subir e popular automaticamente os bancos **PostgreSQL** e **MongoDB** utilizando **Docker** e scripts em **Python**.  
O processo de carga utiliza datasets no formato **CSV**, que são lidos pelos scripts e inseridos nos bancos seguindo o DDL específico de cada um.

Na **primeira vez** que os containers são inicializados, os scripts responsáveis por criar tabelas/coleções e inserir os dados são executados automaticamente.

---

## Pré-requisitos

Antes de iniciar, certifique-se de que:

- Você possui o **Docker** instalado na máquina.
- As portas **5432** (Postgres) e **27017** (MongoDB) estão disponíveis no ambiente local.

---

## Como subir os containers

Dentro da pasta raiz do projeto, execute:

`docker compose up -d`

Os contêineres serão iniciados em segundo plano e os bancos serão automaticamente populados na primeira execução.

---

## Como acessar o Postgres

- **Usuário:** `root`  
- **Senha:** `1234`  
- **Host:** `localhost`  
- **Porta:** `5432`

## Como acessar o MongoDB

- **Usuário:** `root`  
- **Senha:** `1234`  
- **Host:** `localhost`  
- **Porta:** `27017`

## Estrutura dos scripts

- `seed_postgres.py` — Insere os dados no postgres a partir do dataset em CSV.
- `seed_mongo.py` — Insere os dados no mongoDB a partir do dataset em CSV.
- `mongo_ddl.js` — Cria o banco de dados e a coleção "products" no mongoDB.
- `postgres_ddl.js` — Cria as tabelas necessárias para armazenar os dados no postgres.
