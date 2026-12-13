# Grupo 02 — Clínica Veterinária

API REST desenvolvida com Django e Django REST Framework para cadastrar pets, acompanhar a vacinação e gerenciar tutores, veterinários e consultas.

## Integrantes

- Alana Dos Santos Farias
- Gabriel José Conceição Da Silva
- Iolanda De Araujo Silva Mendes
- Nyvila Carvalho Da Silva
- Pietro Arthur Silva Pinto

## O que mudou na Entrega 2

- O SQLite deu lugar ao MySQL, executado com Docker Compose.
- O banco ganhou três entidades: `Tutor`, `Veterinario` e `Consulta`.
- O cadastro de pets passou a receber o ID do tutor. A listagem ganhou um filtro por tutor.
- As novas entidades ganharam rotas CRUD e foram registradas no painel administrativo.
- A API passou a retornar `409 Conflict` ao tentar excluir um tutor com pets vinculados ou um veterinário com consultas vinculadas.

## Como rodar do zero no Windows

Você precisa de Git, Python e Docker Desktop. O ambiente validado usou Python 3.14 e MySQL 8.4. A imagem `mysql:8.4` está configurada no Compose desta revisão, enquanto o enunciado solicita MySQL 8.0.

Abra o Docker Desktop. No PowerShell, rode:

```powershell
git clone https://github.com/Gabriel-Infor/projeto-backend-veterinaria.git
cd projeto-backend-veterinaria
```

Se ainda não existir um `.env`, copie o arquivo de exemplo:

```powershell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Confira o `.env` antes de subir o banco. Use `DB_HOST=127.0.0.1` e mantenha os valores correspondentes em `MYSQL_DATABASE` e `DB_NAME`, `MYSQL_USER` e `DB_USER`, `MYSQL_PASSWORD` e `DB_PASSWORD`, `MYSQL_PORT` e `DB_PORT`. A aplicação usa o usuário próprio do MySQL. Guarde as senhas reais no `.env` local.

Suba o MySQL:

```powershell
docker compose up -d
docker compose ps
```

Quando o serviço `db` aparecer como `healthy`, instale as dependências e prepare o Django:

```powershell
py -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe manage.py check
.\venv\Scripts\python.exe manage.py migrate
.\venv\Scripts\python.exe manage.py showmigrations pets
.\venv\Scripts\python.exe manage.py createsuperuser
.\venv\Scripts\python.exe manage.py runserver
```

Com o servidor rodando, abra a API em `http://127.0.0.1:8000/api/` ou o painel administrativo em `http://127.0.0.1:8000/admin/`.

## Banco de dados

```mermaid
erDiagram
    TUTOR o|--o{ PET : "é responsável por"
    PET ||--o{ CONSULTA : "tem"
    VETERINARIO ||--o{ CONSULTA : "atende"
```

| Entidade | Campos principais | Relacionamentos e regras de exclusão |
|---|---|---|
| Tutor | Nome, CPF, telefone, e-mail, endereço e data de criação | CPF e e-mail únicos. Um tutor pode ter vários pets. `PROTECT` impede excluir um tutor com pets vinculados. |
| Pet | Nome, espécie, raça, nascimento, peso, vacinação, tutor e data de criação | A FK `tutor_id` aceita nulo no banco para acomodar registros anteriores. A API exige um ID de tutor válido ao cadastrar. |
| Veterinário | Nome, CRMV, especialidade, telefone, e-mail, ativo e data de criação | CRMV e e-mail únicos. `PROTECT` impede excluir um veterinário com consultas vinculadas. |
| Consulta | Pet, veterinário, data e hora, motivo, valor, status, observações e data de criação | Cada consulta requer um pet e um veterinário. `CASCADE` remove as consultas associadas quando o pet é excluído pelo Django. |

A migration `0001` cria a estrutura inicial de pets. A `0002` cria as novas entidades e adiciona o relacionamento entre pet e tutor. Ambas foram aplicadas no MySQL.

### Evidências no DBeaver

![Tabelas da clínica no MySQL](docs/dbeaver-tabelas.png)

![Diagrama do banco e relacionamentos no DBeaver](docs/dbeaver-diagrama.png)

## Endpoints

| Método | Rota | Operação |
|---|---|---|
| GET | `/api/` | Lista os recursos da API. |
| GET / POST | `/api/pets/` | Lista ou cadastra pets. |
| GET / PUT / PATCH / DELETE | `/api/pets/{id}/` | Consulta, atualiza ou exclui um pet. |
| POST | `/api/pets/{id}/vacinar/` | Marca um pet como vacinado. |
| GET | `/api/pets/resumo/` | Mostra o total de pets, vacinados, não vacinados e a contagem por espécie. |
| GET / POST | `/api/tutores/` | Lista ou cadastra tutores. |
| GET / PUT / PATCH / DELETE | `/api/tutores/{id}/` | Consulta, atualiza ou exclui um tutor. |
| GET / POST | `/api/veterinarios/` | Lista ou cadastra veterinários. |
| GET / PUT / PATCH / DELETE | `/api/veterinarios/{id}/` | Consulta, atualiza ou exclui um veterinário. |
| GET / POST | `/api/consultas/` | Lista ou cadastra consultas. |
| GET / PUT / PATCH / DELETE | `/api/consultas/{id}/` | Consulta, atualiza ou exclui uma consulta. |

A listagem de pets aceita os filtros `especie`, `vacinado` e `tutor`. Exemplo: `GET /api/pets/?especie=gato&vacinado=true&tutor=1`.

## Exemplos de cadastro

Envie o corpo como `application/json`. Cadastre o tutor e o veterinário primeiro. Depois, use os IDs retornados ao cadastrar o pet e a consulta. Para a consulta, escolha uma data futura.

### Tutor — `POST /api/tutores/`

```json
{
  "nome": "Ana Teste",
  "cpf": "58392174006",
  "telefone": "11900000001",
  "email": "ana.teste.api@example.com"
}
```

### Veterinário — `POST /api/veterinarios/`

```json
{
  "nome": "Rafael Teste",
  "crmv": "SP-12345",
  "especialidade": "Clínica geral",
  "telefone": "11900000002",
  "email": "rafael.teste.api@example.com"
}
```

### Pet — `POST /api/pets/`

```json
{
  "nome": "Mimi",
  "especie": "gato",
  "data_nascimento": "2022-05-10",
  "peso_kg": "4.25",
  "tutor": 1
}
```

### Consulta — `POST /api/consultas/`

```json
{
  "pet": 1,
  "veterinario": 1,
  "data_hora": "2027-05-20T14:00:00-03:00",
  "motivo": "Avaliação de rotina",
  "valor": "150.00",
  "observacoes": "Consulta de teste"
}
```

## Validação no Postman

Com o servidor rodando, importe a [coleção de requisições](docs/clinica-veterinaria.postman_collection.json) para usar as requisições de pets como ponto de partida. Para os cadastros da Entrega 2, use as rotas e os exemplos de JSON deste README.

| Cenário testado | Resultado observado |
|---|---|
| Acessar a raiz da API, listar pets e consultar o resumo | `200 OK` |
| Cadastrar tutor, pet, veterinário e consulta | `201 Created` |
| Filtrar pets por tutor e por vacinação | `200 OK` |
| Cadastrar pet com ID de tutor inexistente | `400 Bad Request` |
| Vacinar um pet pela primeira vez | `200 OK` |
| Repetir a vacinação do mesmo pet | `409 Conflict` |
| Excluir um tutor que tem um pet vinculado | `409 Conflict` |