
# API - Sabor Express

Projeto com o intuito de utilizar FastAPI em Python para consumos de APIs.

## Stack utilizada

**Back-end:** Python 3.12, FastAPI, JWT (python-jose), Bcrypt (passlib)

## Rodando localmente

Clone o projeto

```bash
git clone https://github.com/rodrigguis/api-sabor-express
```

Entre no diretório do projeto

```bash
cd api-sabor-express
```

Instale as dependências

```bash
pip install -r requirements.txt
```

Inicie o servidor

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

A documentação interativa (Swagger UI) estará disponível em: http://localhost:8000/docs

## Endpoints

| Método | Rota | Descrição | Autenticação |
|--------|------|-----------|--------------|
| `GET` | `/api/hello` | Hello World | Pública |
| `POST` | `/auth/register` | Registrar usuário | Pública |
| `POST` | `/auth/login` | Login (retorna JWT) | Pública |
| `GET` | `/api/restaurantes/` | Listar restaurantes | Bearer Token |
| `GET` | `/api/restaurantes/?restaurante=Nome` | Buscar por nome | Bearer Token |
| `DELETE` | `/api/restaurantes/?restaurante=Nome` | Deletar restaurante | Bearer Token (admin) |

## Testando com Postman ou Insomnia

As collections prontas estão na pasta `docs/`:

| Arquivo | Ferramenta |
|---------|------------|
| `docs/api-sabor-express.postman_collection.json` | Postman |
| `docs/api-sabor-express.insomnia_collection.json` | Insomnia |

### Importando no Postman

1. Abra o Postman
2. Clique em **Import** (canto superior esquerdo)
3. Arraste o arquivo `docs/api-sabor-express.postman_collection.json` ou clique em **Upload Files** e selecione-o
4. A collection **API Sabor Express** aparecerá na barra lateral com todas as chamadas organizadas por pasta

### Importando no Insomnia

1. Abra o Insomnia
2. Clique em **Import** no menu ou use `Ctrl+I`
3. Selecione **From File** e escolha `docs/api-sabor-express.insomnia_collection.json`
4. O workspace **API Sabor Express** será criado com todos os requests

> **Nota:** O Insomnia também consegue importar o arquivo do Postman (`postman_collection.json`), caso prefira usar apenas um dos arquivos.

### Fluxo de uso das collections

1. **Registrar um usuário** — execute o request `Registrar Usuário` na pasta Auth
2. **Fazer login** — execute o request `Login` na pasta Auth
   - **Postman:** o token JWT é salvo automaticamente na variável `{{token}}`
   - **Insomnia:** copie o valor de `access_token` da resposta e cole na variável `token` do environment (menu **Manage Environments**)
3. **Usar endpoints protegidos** — os requests das pastas Restaurantes já enviam o header `Authorization: Bearer {{token}}`

### Exemplos com cURL

**Registrar:**
```bash
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username": "usuario_teste", "password": "senha123"}'
```

**Login:**
```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=usuario_teste&password=senha123"
```

**Listar restaurantes (com token):**
```bash
curl http://localhost:8000/api/restaurantes/ \
  -H "Authorization: Bearer <TOKEN_JWT>"
```

**Buscar restaurante por nome:**
```bash
curl "http://localhost:8000/api/restaurantes/?restaurante=McDonald's" \
  -H "Authorization: Bearer <TOKEN_JWT>"
```

## Testes

```bash
pytest -v
```

