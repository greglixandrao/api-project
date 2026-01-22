# API Project

API FastAPI gerenciada com uv e containerizada com Docker.

## Stack

- **Python**: 3.11+
- **Framework**: FastAPI
- **Gerenciador de dependências**: uv
- **Container**: Docker

## Estrutura do Projeto

```
api-project/
├── src/
│   ├── __init__.py
│   └── main.py         # Aplicação FastAPI
├── pyproject.toml      # Dependências do projeto
├── Dockerfile          # Configuração do container Docker
└── .dockerignore       # Arquivos ignorados no Docker
```

## Endpoints Disponíveis

### GET `/`
Retorna uma mensagem de boas-vindas.

**Resposta:**
```json
{
  "message": "Hello World",
  "status": "success"
}
```

### GET `/health`
Endpoint para verificação de saúde.

**Resposta:**
```json
{
  "status": "healthy"
}
```

## Desenvolvimento

### Pré-requisitos

- Python 3.11+
- uv
- Docker

### Instalação

```bash
# Instalar dependências com uv
uv sync
```

### Rodar localmente

```bash
uv run uvicorn src.main:app --reload
```

A API estará disponível em `http://localhost:8000`

## Docker

### Build da imagem

```bash
docker build -t api-project .
```

### Rodar o container

```bash
docker run -p 8000:8000 api-project
```

## Documentação da API

Após rodar a API, acesse:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
