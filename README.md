# 🥗 DoeFácil — Sistema de Gestão de Doações de Alimentos

O **DoeFácil** é uma aplicação web desenvolvida em Python utilizando Flask e SQLite, com o objetivo de facilitar o gerenciamento de doações de alimentos.

O sistema permite cadastrar doações, consultar alimentos disponíveis, controlar suas respectivas quantidades e datas de validade, atualizar o status das doações e excluir registros.

Desenvolvido como um MVP (*Minimum Viable Product*) acadêmico, o projeto aplica conceitos de engenharia de software, organização modular, persistência de dados, versionamento de código, testes automatizados e integração contínua.

---

## 🎯 Objetivo do Projeto

Desenvolver uma solução simples e funcional para organizar o registro e o acompanhamento de doações de alimentos, contribuindo para uma gestão mais eficiente das informações.

## ⚙️ Funcionalidades

- Cadastro de doações de alimentos.
- Registro da quantidade disponível.
- Controle da data de validade.
- Identificação do doador.
- Listagem das doações cadastradas.
- Atualização do status para "Doado".
- Exclusão de registros.
- Validação dos dados informados.
- Persistência dos dados utilizando SQLite.

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.12 | Linguagem principal |
| Flask | Framework para desenvolvimento web |
| SQLite | Banco de dados relacional |
| HTML5 | Estrutura da interface |
| CSS3 | Estilização da aplicação |
| Jinja2 | Renderização dinâmica de páginas |
| Pytest | Testes automatizados |
| Pytest-Cov | Análise da cobertura dos testes |
| Git | Controle de versão |
| GitHub | Hospedagem do repositório |
| GitHub Actions | Automação da integração contínua |

## 📁 Estrutura do Projeto

```text
projeto-software/
│
├── .github/
│   └── workflows/
│       └── ci.yml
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
├── instance/
│   └── doacoes.db
│
├── tests/
│   └── test_app.py
│
├── .gitignore
├── app.py
├── requirements.txt
└── README.md
```

## 🏗️ Organização dos Módulos

- **app/__init__.py:** configuração e inicialização da aplicação Flask.
- **app/database.py:** conexão com o banco de dados e operações relacionadas à sua inicialização.
- **app/routes.py:** definição das rotas e regras de processamento das solicitações.
- **app/templates/:** armazenamento dos templates HTML utilizados na interface.
- **app/static/:** armazenamento dos arquivos estáticos, como CSS.
- **instance/:** armazenamento do banco de dados SQLite.
- **tests/:** implementação dos testes automatizados.
- **app.py:** ponto de entrada para execução da aplicação.
- **.github/workflows/:** armazenamento dos arquivos de configuração dos workflows do GitHub Actions.

## 🚀 Como Executar o Projeto

### 1. Pré-requisitos

- Python 3.12.
- Git.
- Pip.

### 2. Clonar o repositório

```bash
git clone https://github.com/gustavomaarcelino/projeto-software-mvp.git
```

### 3. Entrar na pasta do projeto

```bash
cd projeto-software-mvp
```

### 4. Criar um ambiente virtual

Windows:

```powershell
python -m venv .venv
```

### 5. Ativar o ambiente virtual

```powershell
.venv\Scripts\Activate.ps1
```

### 6. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 7. Executar a aplicação

```bash
python app.py
```

A aplicação estará disponível em:

http://127.0.0.1:5000

## 🧪 Testes Automatizados

O projeto utiliza **Pytest** para verificar o comportamento das principais funcionalidades da aplicação.

Para executar os testes:

```bash
python -m pytest -v
```

Os testes contemplam:

- Exibição da página inicial.
- Cadastro de doações.
- Atualização do status das doações.
- Exclusão de registros.
- Rejeição de quantidades inválidas.

Os testes utilizam um banco de dados temporário, evitando alterações nos dados locais da aplicação.

### Cobertura de Testes

O projeto utiliza **Pytest-Cov** para acompanhar a cobertura dos testes automatizados.

Para executar os testes com relatório de cobertura:

```bash
python -m pytest -v --cov=app --cov-report=term
```

O relatório apresenta informações sobre a cobertura do código da aplicação.

## 🔄 Integração Contínua (CI)

O projeto utiliza **GitHub Actions** para automatizar a execução dos testes e acompanhar a qualidade do código.

A pipeline de integração contínua está definida no arquivo:

```text
.github/workflows/ci.yml
```

### Etapas da pipeline

1. **Checkout:** obtém o código-fonte do repositório utilizando `actions/checkout@v4`.
2. **Configuração do ambiente:** prepara o ambiente com Python 3.12 utilizando `actions/setup-python@v5`.
3. **Instalação das dependências:** atualiza o Pip, instala as dependências do projeto e adiciona Pytest e Pytest-Cov.
4. **Execução dos testes:** executa os testes automatizados utilizando Pytest.
5. **Cobertura de código:** calcula a cobertura da aplicação utilizando Pytest-Cov.

### Gatilhos de execução

A pipeline é executada automaticamente nos seguintes eventos:

- Push nas branches `main` e `feature/technical-improvements`.
- Pull Requests direcionados à branch `main`.

Essa automação permite identificar falhas nos testes e acompanhar a cobertura do código, contribuindo para a qualidade e confiabilidade da aplicação.

## 🔀 Versionamento

O desenvolvimento utiliza **Git e GitHub** para controle de versão.

As alterações são registradas por meio de commits descritivos, permitindo acompanhar a evolução do projeto e manter o histórico de desenvolvimento.

## 📌 Status do Projeto

**Concluído.**

O DoeFácil foi desenvolvido e finalizado como um MVP acadêmico para a disciplina de Projeto de Software.

O projeto contempla uma aplicação web funcional, persistência de dados com SQLite, organização modular, testes automatizados e integração contínua com GitHub Actions.

A solução demonstra a aplicação prática de conceitos de engenharia de software durante o ciclo de desenvolvimento.

## 👨‍💻 Autor

Desenvolvido como projeto acadêmico para a disciplina de Projeto de Software.

**GitHub:** [gustavomaarcelino](https://github.com/gustavomaarcelino)