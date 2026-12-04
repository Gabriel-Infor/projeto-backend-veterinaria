# Grupo 02 — Clínica Veterinária

## Descrição

API desenvolvida com Django para cadastrar os pets atendidos por uma clínica veterinária e acompanhar a vacinação de cada animal.

## Integrantes

- Alana Dos Santos Farias
- Gabriel José Conceição Da Silva
- Iolanda De Araujo Silva Mendes
- Nyvila Carvalho Da Silva
- Pietro Arthur Silva Pinto

## Como rodar o projeto

No terminal do Windows, a partir da pasta que contém o arquivo `manage.py`, execute:

    python -m venv venv
    .\venv\Scripts\python.exe -m pip install -r requirements.txt
    .\venv\Scripts\python.exe manage.py migrate
    .\venv\Scripts\python.exe manage.py runserver

Com o servidor rodando, acesse http://127.0.0.1:8000/.