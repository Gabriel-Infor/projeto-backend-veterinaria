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

Pré-requisito: Python 3.12 ou superior. Confira com python --version antes de criar o ambiente virtual.

No terminal do Windows, a partir da pasta que contém o arquivo `manage.py`, execute:

    python -m venv venv
    .\venv\Scripts\python.exe -m pip install -r requirements.txt
    .\venv\Scripts\python.exe manage.py migrate
    .\venv\Scripts\python.exe manage.py runserver

Com o servidor rodando, acesse http://127.0.0.1:8000/api/pets/.

## Endpoints da API

| Método | Caminho | O que faz | Status esperado |
|---|---|---|---|
| GET | `/api/pets/` | Lista os pets cadastrados. | `200 OK` |
| POST | `/api/pets/` | Cadastra um pet. | `201 Created` |
| GET | `/api/pets/{id}/` | Consulta um pet pelo ID. | `200 OK` |
| PUT | `/api/pets/{id}/` | Atualiza o cadastro com os campos obrigatórios. | `200 OK` |
| PATCH | `/api/pets/{id}/` | Atualiza os campos enviados. | `200 OK` |
| DELETE | `/api/pets/{id}/` | Exclui um pet. | `204 No Content` |
| POST | `/api/pets/{id}/vacinar/` | Marca o pet como vacinado. | `200 OK` ou `409 Conflict` se já estiver vacinado |
| GET | `/api/pets/resumo/` | Mostra os totais de pets, de vacinação e por espécie. | `200 OK` |

A listagem aceita os filtros `especie` (`cao`, `gato`, `ave` ou `outro`) e `vacinado` (`true` ou `false`). Exemplo de filtro combinado: `/api/pets/?especie=gato&vacinado=false`.

## Exemplos de requisição e resposta

### Cadastro de pet

Envie um `POST` para `/api/pets/` com `Content-Type: application/json`.

```json
{
  "nome": "Mimi",
  "especie": "gato",
  "raca": "Sem raça definida",
  "data_nascimento": "2022-05-10",
  "peso_kg": "4.25",
  "vacinado": false
}
```

Exemplo de resposta `201 Created`. A API preenche `id` e `criado_em` automaticamente.

```json
{
  "id": 4,
  "nome": "Mimi",
  "especie": "gato",
  "raca": "Sem raça definida",
  "data_nascimento": "2022-05-10",
  "peso_kg": "4.25",
  "vacinado": false,
  "criado_em": "2026-12-04T19:56:26.989519-03:00"
}
```

### Erros esperados

| Status | Como reproduzir |
|---|---|
| `400 Bad Request` | Envie um cadastro com peso igual a zero ou data de nascimento futura. |
| `404 Not Found` | Consulte o ID de um pet depois de excluí-lo. |
| `405 Method Not Allowed` | Envie `PATCH` para `/api/pets/`, sem um ID. |
| `409 Conflict` | Envie `POST` para `/api/pets/{id}/vacinar/` quando o pet já estiver vacinado. |

Exemplo de resposta `400` para peso igual a zero:

```json
{
  "peso_kg": ["O peso do animal precisa ser maior que zero"]
}
```

## Coleção de testes

Importe a [coleção de testes da Clínica Veterinária](docs/clinica-veterinaria.postman_collection.json) no Postman e mantenha o servidor local rodando.

Execute **Cadastrar pet** e copie o `id` da resposta. Substitua os IDs de exemplo nas URLs de consulta, atualização, vacinação e exclusão pelo ID do pet de teste que você acabou de criar. Para verificar o `409`, vacine o mesmo pet duas vezes. Faça a exclusão ao final e repita a consulta para verificar o `404`.