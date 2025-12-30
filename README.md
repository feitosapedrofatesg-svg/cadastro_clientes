# Cadastro de Clientes API

Este projeto consiste em uma **API REST simples** para cadastro de clientes. A aplicação permite cadastrar, listar e excluir clientes, utilizando **FastAPI** e **PostgreSQL**, com execução via **Docker**.

---

## Tecnologias utilizadas

* Python
* FastAPI
* SQLAlchemy
* Pydantic
* PostgreSQL
* Docker e Docker Compose

---

## Estrutura do projeto

```
cadastro_clientes/
├── app/
│   ├── main.py        # Arquivo principal da aplicação
│   ├── routes.py      # Rotas da API
│   ├── models.py      # Modelos do banco de dados
│   ├── schemas.py     # Schemas de validação
│   └── database.py    # Conexão com o banco
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

---

## Como executar o projeto

É necessário ter o **Docker** instalado.

No diretório do projeto, execute:

```bash
docker-compose up --build
```

Após isso, a API ficará disponível em:

```
http://localhost:8000
```

A documentação pode ser acessada em:

```
http://localhost:8000/docs
```

---

## Endpoints disponíveis

### POST /clientes

Utilizado para cadastrar um novo cliente.

### GET /clientes

Retorna a lista de clientes cadastrados.

### DELETE /clientes/{cliente_id}

Remove um cliente pelo ID.

---

## Exemplo de requisição (JSON)

```json
{
  "nome": "Pedro Henrique",
  "documento": "12345678900",
  "email": "pedro@email.com",
  "telefones": [
    {
      "tipo": "CELULAR",
      "numero": "11999999999"
    }
  ],
  "enderecos": [
    {
      "tipo": "RESIDENCIAL",
      "tipo_logradouro": "Rua",
      "logradouro": "Rua A",
      "numero": "100",
      "bairro": "Centro",
      "cidade": "São Paulo",
      "estado": "SP",
      "cep": "01001000"
    }
  ]
}
```

---

## Observações

Este projeto tem como objetivo praticar conceitos básicos de:

* APIs REST
* Integração com banco de dados
* Uso de Docker
* Validação de dados

---

## Autor

Pedro Henrique Feitosa 
