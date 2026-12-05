# Sistema de Gestão Comercial

## 1. Sobre o projeto

O Sistema de Gestão Comercial é uma aplicação desktop desenvolvida em Python, utilizando Tkinter e PostgreSQL, com o objetivo de integrar o gerenciamento de estoque e o controle de vendas.

O projeto será desenvolvido inicialmente de maneira independente, mas seguindo uma arquitetura modular que permita sua futura integração ao projeto principal Home Lab.

A aplicação deverá permitir o gerenciamento de produtos, movimentações de estoque, vendas, clientes e fornecedores, mantendo todas as informações centralizadas no banco de dados.

## 2. Objetivos

- Desenvolver um sistema integrado de estoque e vendas.
- Garantir a consistência das informações armazenadas.
- Organizar o código em módulos independentes.
- Aplicar boas práticas de desenvolvimento.
- Separar interface, regras de negócio e acesso aos dados.
- Preparar o sistema para futuramente utilizar uma API e um banco de dados remoto.

## 3. Tecnologias

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal |
| Tkinter | Interface gráfica |
| PostgreSQL | Banco de dados |
| Psycopg | Comunicação com PostgreSQL |
| Python-dotenv | Gerenciamento de variáveis de ambiente |
| Pytest | Testes automatizados |
| Git | Versionamento |

## 4. Modelo de negócio

O sistema será dividido nos seguintes módulos:

### Produtos
- Cadastro de produtos.
- Consulta de produtos.
- Edição de informações.
- Desativação de produtos.
- Controle de preços e custos.

### Estoque
- Registro de entradas.
- Registro de saídas.
- Consulta de quantidades disponíveis.
- Histórico de movimentações.
- Controle de estoque mínimo.

### Vendas
- Criação de vendas.
- Adição de produtos.
- Cálculo de valores.
- Validação de disponibilidade.
- Registro de vendas.
- Cancelamento de vendas.

### Clientes
- Cadastro de clientes.
- Consulta de informações.
- Histórico de compras.

### Fornecedores
- Cadastro de fornecedores.
- Consulta de informações.
- Relacionamento com produtos.

### Relatórios
- Histórico de vendas.
- Consulta de movimentações.
- Indicadores comerciais.

### Usuários
- Cadastro e gerenciamento de usuários.
- Controle de acesso.
- Identificação do responsável pelas operações.

## 5. Regras de negócio

1. Um produto poderá possuir diversas movimentações de estoque.
2. Uma venda poderá conter vários produtos.
3. Uma venda concluída deverá gerar a respectiva baixa de estoque.
4. Não será permitido vender quantidades superiores ao estoque disponível.
5. Uma venda cancelada deverá gerar a reversão da movimentação correspondente.
6. Todas as movimentações deverão possuir registro histórico.
7. O preço praticado em uma venda deverá ser preservado no histórico, mesmo que o preço cadastrado do produto seja alterado posteriormente.
8. As operações de venda e atualização do estoque deverão ser executadas em uma transação de banco de dados.
9. As informações financeiras deverão utilizar tipos numéricos com precisão decimal.

## 6. Arquitetura

O projeto utilizará uma arquitetura em camadas.

### Interface (Tkinter)
Responsável pela apresentação das informações e interação com o usuário.

### Services
Responsável pelas regras de negócio, validações e coordenação das operações.

### Repositories
Responsável pela comunicação com o banco de dados, incluindo consultas, inserções, atualizações e exclusões.

### Models
Responsável pela representação das entidades do sistema.

### Database
Responsável pela conexão e estrutura de persistência dos dados.

### Fluxo de comunicação

Interface → Services → Repositories → Database.

A interface não deverá executar consultas SQL diretamente nem conter regras de negócio.

## 7. Estrutura de diretórios

```text
sistema_gestao/
│
├── main.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── README.md
├── TAREFAS.md
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   └── database.py
│
├── database/
│   ├── __init__.py
│   ├── connection.py
│   ├── migrations/
│   └── seeds/
│
├── models/
│   ├── __init__.py
│   ├── produto.py
│   ├── venda.py
│   ├── item_v