# API Biblioteca

API REST para gerenciar livros e empréstimos de uma biblioteca, feita com **Django** e **Django REST Framework (DRF)**.

Projeto de estudo focado em back-end: models, serializers, views baseadas em classe, rotas, validações e regras de negócio.

## Funcionalidades

- CRUD completo de **livros**
- CRUD completo de **empréstimos**
- Validação automática dos dados (campos obrigatórios, e-mail válido, livro existente)
- Regra de negócio: **um livro não pode ser emprestado enquanto outro empréstimo dele estiver em aberto** (sem data de devolução)
- Proteção de dados: **não é possível apagar um livro que possui empréstimos vinculados**

## Tecnologias

- Python 3.13
- Django
- Django REST Framework
- SQLite (banco padrão do Django)

## Como rodar o projeto

### 1. Clonar o repositório

```bash
git clone <https://github.com/kaiquexrr/API_BIBLIOTECA>
cd api_biblioteca
```

### 2. Criar e ativar o ambiente virtual

Windows (PowerShell):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Criar o banco de dados

```bash
python manage.py migrate
```

### 5. (Opcional) Criar um superusuário para usar o painel de admin

```bash
python manage.py createsuperuser
```

### 6. Iniciar o servidor

```bash
python manage.py runserver
```

A API ficará disponível em `http://127.0.0.1:8000/`.

- Painel de admin: `http://127.0.0.1:8000/admin/`
- Lista de livros: `http://127.0.0.1:8000/livros/`

O DRF oferece uma tela de testes no navegador em cada rota, onde é possível enviar requisições GET, POST, PUT e DELETE.

## Endpoints

| Método | Rota                    | Descrição                     |
|--------|-------------------------|-------------------------------|
| GET    | `/livros/`              | Lista todos os livros         |
| POST   | `/livros/`              | Cadastra um novo livro        |
| GET    | `/livros/<id>/`         | Detalha um livro              |
| PUT    | `/livros/<id>/`         | Atualiza um livro             |
| DELETE | `/livros/<id>/`         | Apaga um livro                |
| GET    | `/emprestimos/`         | Lista todos os empréstimos    |
| POST   | `/emprestimos/`         | Registra um novo empréstimo   |
| GET    | `/emprestimos/<id>/`    | Detalha um empréstimo         |
| PUT    | `/emprestimos/<id>/`    | Atualiza um empréstimo        |
| DELETE | `/emprestimos/<id>/`    | Apaga um empréstimo           |

## Exemplos de uso

### Cadastrar um livro

`POST /livros/`

```json
{
    "titulo": "Dom Casmurro",
    "autor": "Machado de Assis",
    "descricao": "Bentinho narra suas dúvidas sobre Capitu.",
    "data_publicacao": "1899-01-01",
    "editora": "Editora 34"
}
```

Resposta: `201 Created`

```json
{
    "id": 2,
    "titulo": "Dom Casmurro",
    "autor": "Machado de Assis",
    "descricao": "Bentinho narra suas dúvidas sobre Capitu.",
    "data_publicacao": "1899-01-01",
    "editora": "Editora 34"
}
```

### Registrar um empréstimo

`POST /emprestimos/`

```json
{
    "livro": 2,
    "usuario": "joao",
    "email": "joao@email.com"
}
```

A data do empréstimo é preenchida automaticamente. Enquanto `data_devolucao` estiver vazia, o livro é considerado emprestado.

### Registrar a devolução

`PUT /emprestimos/<id>/`

```json
{
    "livro": 2,
    "usuario": "joao",
    "email": "joao@email.com",
    "data_devolucao": "2026-11-25"
}
```

## Regras de negócio

- Um livro só pode ser emprestado se **não houver** empréstimo dele com `data_devolucao` vazia.
- Um livro com empréstimos vinculados (mesmo já devolvidos) **não pode ser apagado**.

## Códigos de resposta

| Código | Significado                                                              |
|--------|--------------------------------------------------------------------------|
| 200    | Sucesso (consulta ou atualização)                                        |
| 201    | Registro criado                                                          |
| 204    | Registro apagado (sem corpo na resposta)                                 |
| 400    | Dados inválidos (campo ausente, e-mail inválido, livro já emprestado...) |
| 404    | Registro não encontrado                                                  |
| 409    | Conflito: livro possui empréstimos e não pode ser apagado                |

### Exemplo de erro: livro já emprestado

`POST /emprestimos/` com um livro que está em aberto retorna `400`:

```json
{
    "non_field_errors": [
        "O livro selecionado já está emprestado."
    ]
}
```

## Estrutura do projeto

```
api_biblioteca/
├── api/
│   ├── models.py        # Livro e Emprestimo
│   ├── serializers.py   # conversão model <-> JSON e validações
│   ├── views.py         # lógica de cada endpoint
│   ├── urls.py          # rotas do app
│   └── admin.py         # registro dos models no admin
├── setup/
│   ├── settings.py      # configurações do projeto
│   └── urls.py          # rotas principais
├── manage.py
└── requirements.txt
```

## Próximos passos

- Testes automatizados com `APITestCase`
- Filtros e paginação
- Autenticação
- Model separado para autores

## Autor

Kaique de Sousa

- GitHub: [github.com/kaiquexrr](https://github.com/kaiquexrr)
- LinkedIn: [linkedin.com/in/kaiquedesousa](https://linkedin.com/in/kaiquedesousa)