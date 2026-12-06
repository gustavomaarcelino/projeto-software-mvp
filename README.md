# 🥗 DoeFácil — Sistema de Gestão de Doações de Alimentos

O **DoeFácil** é uma aplicação web desenvolvida em Python com Flask e SQLite, cujo objetivo é facilitar o gerenciamento de doações de alimentos.

O sistema permite cadastrar doações, consultar os alimentos disponíveis, atualizar o status das doações e excluir registros.

O projeto foi desenvolvido como um MVP (Minimum Viable Product), aplicando conceitos de engenharia de software, organização de código e testes automatizados.

---

## 🎯 Objetivo do Projeto

Desenvolver uma solução simples para organizar o registro e o acompanhamento de doações de alimentos, contribuindo para uma gestão mais eficiente dessas informações.

## ⚙️ Funcionalidades

- Cadastro de doações de alimentos.
- Registro da quantidade disponível.
- Controle da data de validade.
- Identificação do doador.
- Listagem das doações cadastradas.
- Atualização do status para "Doado".
- Exclusão de registros.
- Validação dos dados informados.

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal |
| Flask | Framework web |
| SQLite | Banco de dados relacional |
| HTML5 | Estrutura da interface |
| CSS3 | Estilização da aplicação |
| Jinja2 | Renderização dinâmica de páginas |
| Pytest | Testes automatizados |
| Git e GitHub | Versionamento de código |

## 📁 Estrutura do Projeto

```text
projeto-software/
│
├── app/
│   ├── static/
│   │   └── style.css
│   │
│   ├── templates/
│   │   └── index.html
│   │
│   ├── __init__.py
│   ├── database.py
│   └── routes.py
│
├── tests/
│   └── test_app.py
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

### Organização dos módulos

- **app/__init__.py:** configuração e inicialização da aplicação Flask.
- **app/database.py:** conexão e operações de inicialização do banco de dados.
- **app/routes.py:** definição das rotas e regras de processamento das solicitações.
- **app/templates/:** arquivos HTML da aplicação.
- **app/static/:** arquivos CSS.
- **tests/:** testes automatizados.
- **app.py:** ponto de entrada da aplicação.

## 🚀 Como Executar o Projeto

### 1. Pré-requisitos

- Python 3.10 ou superior.
- Git.
- Pip.

### 2. Clonar o repositório

```bash
git clone https://github.com/gustavomaarcelino/projeto-software-mvp.git
```

### 3. Entrar na pasta

```bash
cd projeto-software-mvp
```

### 4. Criar um ambiente virtual

Windows:

```powershell
python -m venv .venv
```

Ativar:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 6. Executar a aplicação

```bash
python app.py
```

A aplicação estará disponível em:

http://127.0.0.1:5000

## 🧪 Testes Automatizados

O projeto utiliza Pytest para verificar o comportamento das principais funcionalidades.

Para executar os testes:

```bash
python -m pytest -v
```

Os testes contemplam:

- Exibição da página inicial.
- Cadastro de doações.
- Atualização do status.
- Exclusão de doações.
- Rejeição de quantidades inválidas.

Os testes utilizam um banco de dados temporário, evitando alterações nos dados locais da aplicação.

## 🔀 Versionamento

O desenvolvimento utiliza Git e GitHub para controle de versão.

As alterações são registradas por meio de commits descritivos, permitindo acompanhar a evolução do projeto.

## 📌 Status do Projeto

**Em desenvolvimento.**

O DoeFácil é um MVP acadêmico em evolução. Novas melhorias, testes e recursos de qualidade de software poderão ser incorporados durante as próximas etapas.

## 👨‍💻 Autor

Desenvolvido como projeto acadêmico para a disciplina de Projeto de Software.