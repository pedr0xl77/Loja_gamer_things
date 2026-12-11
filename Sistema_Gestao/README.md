# Sistema de Gestão Comercial

## 1. Sobre o projeto

O Sistema de Gestão Comercial é um projeto de aplicação desktop desenvolvido em Python, utilizando Tkinter e PostgreSQL.

Seu objetivo é oferecer uma solução para gerenciamento comercial, integrando cadastro de produtos, controle de estoque e gerenciamento de vendas.

O projeto está sendo desenvolvido de maneira modular, com separação entre interface gráfica, regras de negócio e acesso aos dados.

Futuramente, o sistema será preparado para integração com a infraestrutura do projeto Home Lab.

## 2. Objetivos do projeto

- Desenvolver um sistema de gestão comercial.
- Implementar controle de produtos e estoque.
- Gerenciar vendas e movimentações.
- Utilizar PostgreSQL para persistência dos dados.
- Organizar o código em módulos independentes.
- Aplicar boas práticas de desenvolvimento.
- Preparar o sistema para uma futura integração com uma API no Home Lab.

## 3. Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal |
| Tkinter | Interface gráfica |
| PostgreSQL | Banco de dados |
| Psycopg | Comunicação com PostgreSQL |
| Python-dotenv | Gerenciamento de variáveis de ambiente |
| Pytest | Testes automatizados |
| Git | Versionamento |

## 4. Estado atual do projeto

O projeto encontra-se na fase inicial de estruturação e configuração do ambiente de desenvolvimento.

### 4.1 O que já foi realizado

- [x] Criação do repositório Git.
- [x] Configuração do versionamento.
- [x] Criação do arquivo `.gitignore`.
- [x] Criação do ambiente virtual Python (`.venv`).
- [x] Instalação das dependências iniciais.
- [x] Criação do `requirements.txt`.
- [x] Criação da estrutura inicial de diretórios.
- [x] Criação dos arquivos `__init__.py` necessários.
- [x] Criação do arquivo `.env`.
- [x] Criação do arquivo `.env.example`.
- [x] Configuração do carregamento de variáveis de ambiente.
- [x] Criação de `config/settings.py`.
- [x] Teste de importação e leitura das configurações.
- [x] Teste de funcionamento do Tkinter em `app.py`.

### 4.2 O que ainda será desenvolvido

- [ ] Configuração do PostgreSQL.
- [ ] Criação da conexão entre Python e PostgreSQL.
- [ ] Modelagem das tabelas.
- [ ] Desenvolvimento dos módulos de produtos.
- [ ] Desenvolvimento do controle de estoque.
- [ ] Desenvolvimento do módulo de vendas.
- [ ] Implementação das regras de negócio.
- [ ] Desenvolvimento das interfaces gráficas.
- [ ] Implementação dos testes automatizados.
- [ ] Preparação para integração com o Home Lab.

## 5. Estrutura do projeto

A estrutura está sendo desenvolvida gradualmente. Abaixo estão identificados os diretórios e arquivos existentes e aqueles planejados para as próximas etapas.

**Legenda:**
- `[EXISTENTE]` Arquivo ou diretório já criado.
- `[PLANEJADO]` Arquivo ou diretório previsto para desenvolvimento futuro.

```text
Sistema_gestao/
│
├── .venv/                      [EXISTENTE - local]
├── .env                        [EXISTENTE]
├── .env.example                [EXISTENTE]
├── .gitignore                  [EXISTENTE]
├── app.py                      [EXISTENTE]
├── requirements.txt            [EXISTENTE]
├── README.md                   [EXISTENTE]
├── TAREFAS.md                  [EXISTENTE]
│
├── config/                     [EXISTENTE]
│   ├── __init__.py             [EXISTENTE]
│   └── settings.py              [EXISTENTE]
│
├── database/                   [EXISTENTE]
│   ├── __init__.py             [EXISTENTE]
│   ├── connection.py           [PLANEJADO]
│   ├── migrations/             [PLANEJADO]
│   └── seeds/                  [PLANEJADO]
│
├── models/                     [EXISTENTE]
│   ├── __init__.py             [EXISTENTE]
│   ├── produto.py              [PLANEJADO]
│   ├── venda.py                [PLANEJADO]
│   └── item_venda.py           [PLANEJADO]
│
├── repositories/               [EXISTENTE]
│   ├── __init__.py             [EXISTENTE]
│   ├── produto_repository.py   [PLANEJADO]
│   └── venda_repository.py     [PLANEJADO]
│
├── services/                   [EXISTENTE]
│   ├── __init__.py             [EXISTENTE]
│   ├── produto_service.py      [PLANEJADO]
│   ├── estoque_service.py      [PLANEJADO]
│   └── venda_service.py        [PLANEJADO]
│
├── interfaces/                 [EXISTENTE]
│   ├── __init__.py             [EXISTENTE]
│   ├── main_window.py          [PLANEJADO]
│   └── telas/                  [PLANEJADO]
│
├── tests/                      [EXISTENTE]
│   ├── __init__.py             [EXISTENTE]
│   ├── test_produtos.py        [PLANEJADO]
│   └── test_vendas.py          [PLANEJADO]
│
└── docs/                       [EXISTENTE]
    └── documentos futuros      [PLANEJADO]
```

**Observações:**

- Os arquivos marcados como planejados ainda não foram implementados.
- Os diretórios existentes já possuem sua estrutura inicial.
- O ambiente `.venv` existe apenas localmente e não deve ser versionado.
- Novos arquivos serão adicionados conforme cada etapa do desenvolvimento for concluída.
- A estrutura poderá ser ajustada conforme as necessidades reais do sistema.

## 6. Organização da arquitetura

O projeto seguirá uma arquitetura modular em camadas.

| Diretório | Responsabilidade |
|---|---|
| `config/` | Configurações da aplicação |
| `database/` | Conexão e persistência dos dados |
| `models/` | Representação das entidades |
| `repositories/` | Operações de acesso aos dados |
| `services/` | Regras de negócio e validações |
| `interfaces/` | Interfaces gráficas |
| `tests/` | Testes automatizados |
| `docs/` | Documentação complementar |

O fluxo planejado de comunicação será:

**Interfaces → Services → Repositories → Database**

A interface gráfica não deverá acessar diretamente o banco de dados nem concentrar regras de negócio.

## 7. Regras de negócio planejadas

O sistema deverá respeitar as seguintes regras:

1. Um produto poderá possuir diversas movimentações de estoque.
2. Uma venda poderá conter vários produtos.
3. Uma venda concluída deverá gerar a baixa correspondente no estoque.
4. Não será permitido vender quantidades superiores ao estoque disponível.
5. Uma venda cancelada deverá reverter a movimentação correspondente.
6. As movimentações deverão possuir histórico.
7. O preço praticado deverá ser preservado no histórico da venda.
8. Operações críticas deverão utilizar transações no banco de dados.
9. Valores financeiros deverão utilizar tipos numéricos com precisão decimal.

Essas regras ainda serão implementadas e testadas durante o desenvolvimento.

## 8. Planejamento de desenvolvimento

O projeto será desenvolvido de maneira incremental, seguindo as seguintes etapas:

| Etapa | Descrição | Situação |
|---|---|---|
| 01 | Planejamento e estruturação | Em andamento |
| 02 | Configuração do PostgreSQL | Pendente |
| 03 | Módulo de produtos | Pendente |
| 04 | Módulo de estoque | Pendente |
| 05 | Módulo de vendas | Pendente |
| 06 | Interface gráfica | Pendente |
| 07 | Testes e estabilidade | Pendente |
| 08 | Preparação para Home Lab | Pendente |

O acompanhamento detalhado das atividades será realizado no arquivo `TAREFAS.md`.

## 9. Integração futura com Home Lab

Após a implementação e validação da aplicação inicial, o projeto será preparado para integração com a infraestrutura Home Lab.

A arquitetura planejada contará com:

- Servidor PostgreSQL dedicado.
- Servidor de aplicação.
- API para comunicação entre os componentes.
- Servidor DevOps para versionamento e implantação.
- Comunicação protegida entre os servidores.

A integração será realizada posteriormente, sem comprometer a organização modular do sistema.

## 10. Segurança e boas práticas

Durante o desenvolvimento serão adotadas as seguintes práticas:

- Não armazenar credenciais diretamente no código.
- Manter o `.env` protegido pelo `.gitignore`.
- Disponibilizar o `.env.example` como modelo de configuração.
- Separar regras de negócio da interface.
- Utilizar transações em operações críticas.
- Validar os dados antes de armazená-los.
- Manter o projeto versionado com Git.

## 11. Status do projeto

**Fase atual:** Planejamento e estruturação do ambiente.

**Próxima atividade:** Finalizar a documentação inicial e iniciar a configuração do PostgreSQL.

---

Projeto em desenvolvimento — Sistema de Gestão Comercial.