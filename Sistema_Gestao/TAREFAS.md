# TAREFAS — Sistema de Gestão Comercial

Este documento organiza as etapas de desenvolvimento do Sistema de Gestão Comercial.

Cada etapa deverá possuir tarefas, objetivos e critérios de conclusão.

O desenvolvimento será realizado de maneira incremental, garantindo que cada módulo esteja funcional e validado antes de avançarmos.

## Controle de progresso

- [x] Etapa 01 — Planejamento e estruturação
- [ ] Etapa 02 — Banco de dados
- [ ] Etapa 03 — Módulo de produtos
- [ ] Etapa 04 — Módulo de estoque
- [ ] Etapa 05 — Módulo de vendas
- [ ] Etapa 06 — Interface gráfica
- [ ] Etapa 07 — Testes e estabilidade
- [ ] Etapa 08 — Preparação para Home Lab

---

# ETAPA 01 — Planejamento e estruturação

**Objetivo:** Preparar a estrutura inicial do projeto e estabelecer os padrões de desenvolvimento.

### 1.1 — Repositório e versionamento

- [x] Definir o repositório do projeto.
- [x] Inicializar o Git.
- [x] Criar o `.gitignore`.
- [x] Realizar o primeiro commit.
- [x] Definir padrão de nomenclatura de arquivos e diretórios.

### 1.2 — Ambiente Python

- [x] Verificar a instalação do Python.
- [x] Criar ambiente virtual.
- [x] Ativar ambiente virtual.
- [x] Criar `requirements.txt`.
- [x] Instalar as dependências iniciais.
- [x] Validar execução do Python no ambiente.

### 1.3 — Estrutura de diretórios

- [x] Criar diretório `config`.
- [x] Criar diretório `database`.
- [x] Criar diretório `models`.
- [x] Criar diretório `repositories`.
- [x] Criar diretório `services`.
- [x] Criar diretório `interfaces`.
- [x] Criar diretório `tests`.
- [x] Criar diretório `docs`.
- [x] Criar arquivos `__init__.py` necessários.

### 1.4 — Configurações

- [x] Criar `.env`.
- [x] Criar `.env.example`.
- [x] Criar `config/settings.py`.
- [x] Definir variáveis de ambiente.
- [x] Garantir que o `.env` esteja protegido pelo Git.

### 1.5 — Documentação

- [ ] Criar README.md.
- [ ] Criar TAREFAS.md.
- [ ] Documentar o modelo de negócio.
- [ ] Documentar as regras iniciais.
- [ ] Documentar a arquitetura.

**Critério de conclusão:**

Projeto estruturado, ambiente Python funcional, dependências instaladas e documentação inicial criada.

---

# ETAPA 02 — Banco de dados

**Objetivo:** Configurar o PostgreSQL e estabelecer a estrutura inicial de persistência.

### 2.1 — Configuração do PostgreSQL

- [ ] Instalar PostgreSQL.
- [ ] Verificar funcionamento do serviço.
- [ ] Criar banco `gestao_comercial`.
- [ ] Definir usuário de acesso.
- [ ] Configurar permissões necessárias.

### 2.2 — Conexão Python

- [ ] Configurar Psycopg.
- [ ] Criar `database/connection.py`.
- [ ] Implementar abertura de conexão.
- [ ] Implementar tratamento de erros.
- [ ] Implementar encerramento de conexão.
- [ ] Testar consulta simples.
- [ ] Validar utilização das variáveis do `.env`.

### 2.3 — Modelagem do banco

- [ ] Definir tabela de produtos.
- [ ] Definir tabela de clientes.
- [ ] Definir tabela de fornecedores.
- [ ] Definir tabela de usuários.
- [ ] Definir tabela de vendas.
- [ ] Definir tabela de itens de venda.
- [ ] Definir tabela de movimentações de estoque.
- [ ] Definir chaves primárias.
- [ ] Definir chaves estrangeiras.
- [ ] Definir restrições e índices.
- [ ] Documentar relacionamentos.

### 2.4 — Estrutura de banco

- [ ] Criar primeira migration.
- [ ] Implementar criação das tabelas.
- [ ] Criar dados iniciais de teste.
- [ ] Validar integridade referencial.

**Critério de conclusão:**

Banco de dados criado, conexão Python funcional e estrutura inicial validada.

---

# ETAPA 03 — Módulo de produtos

**Objetivo:** Implementar o gerenciamento de produtos.

### 3.1 — Model

- [ ] Criar `models/produto.py`.
- [ ] Definir atributos do produto.
- [ ] Definir representação dos dados.

### 3.2 — Repository

- [ ] Criar `repositories/produto_repository.py`.
- [ ] Implementar cadastro.
- [ ] Implementar consulta por ID.
- [ ] Implementar listagem.
- [ ] Implementar atualização.
- [ ] Implementar desativação.

### 3.3 — Service

- [ ] Criar `services/produto_service.py`.
- [ ] Validar nome do produto.
- [ ] Validar preço.
- [ ] Validar custo.
- [ ] Validar dados obrigatórios.
- [ ] Implementar regras de cadastro.
- [ ] Implementar regras de atualização.

### 3.4 — Testes

- [ ] Testar cadastro.
- [ ] Testar consulta.
- [ ] Testar atualização.
- [ ] Testar desativação.
- [ ] Testar dados inválidos.

**Critério de conclusão:**

Gerenciamento de produtos funcional e validado.

---

# ETAPA 04 — Módulo de estoque

**Objetivo:** Implementar o controle de quantidade e histórico de movimentações.

### 4.1 — Estrutura

- [ ] Criar `repositories/estoque_repository.py`.
- [ ] Criar `services/estoque_service.py`.
- [ ] Definir tipos de movimentação.
- [ ] Definir estrutura do histórico.

### 4.2 — Operações

- [ ] Implementar entrada de produtos.
- [ ] Implementar saída de produtos.
- [ ] Implementar consulta de saldo.
- [ ] Implementar histórico de movimentações.
- [ ] Implementar estoque mínimo.
- [ ] Implementar validação de quantidades.
- [ ] Identificar responsável pela movimentação.

### 4.3 — Testes

- [ ] Testar entrada.
- [ ] Testar saída.
- [ ] Testar saldo.
- [ ] Testar movimentações inválidas.
- [ ] Testar tentativas de saída acima do estoque.

**Critério de conclusão:**

Controle de estoque funcional, com histórico e validações.

---

# ETAPA 05 — Módulo de vendas

**Objetivo:** Implementar o processo de vendas integrado ao estoque.

### 5.1 — Estrutura

- [ ] Criar `models/venda.py`.
- [ ] Criar `models/item_venda.py`.
- [ ] Criar `repositories/venda_repository.py`.
- [ ] Implementar `services/venda_service.py`.
- [ ] Definir estados da venda.

### 5.2 — Processo de venda

- [ ] Implementar criação de venda.
- [ ] Implementar adição de produtos.
- [ ] Implementar remoção de produtos.
- [ ] Implementar cálculo de subtotal.
- [ ] Implementar cálculo do total.
- [ ] Implementar associação com cliente.
- [ ] Validar disponibilidade de estoque.
- [ ] Registrar preço praticado na venda.

### 5.3 — Integração com estoque

- [ ] Implementar baixa automática.
- [ ] Registrar movimentação de saída.
- [ ] Utilizar transações de banco de dados.
- [ ] Garantir rollback em caso de erro.
- [ ] Implementar cancelamento de venda.
- [ ] Implementar reversão da movimentação.
- [ ] Garantir que cancelamentos não gerem duplicidade de estoque.

### 5.4 — Histórico

- [ ] Implementar consulta de vendas.
- [ ] Implementar consulta de itens vendidos.
- [ ] Implementar filtros por período.
- [ ] Implementar consulta por cliente.

### 5.5 — Testes

- [ ] Testar venda simples.
- [ ] Testar venda com vários produtos.
- [ ] Testar venda sem estoque suficiente.
- [ ] Testar atualização do estoque.
- [ ] Testar cancelamento.
- [ ] Testar falhas durante transações.
- [ ] Testar integridade dos dados.

**Critério de conclusão:**

Venda funcional, com baixa automática de estoque e integridade transacional.

---

# ETAPA 06 — Interface gráfica

**Objetivo:** Desenvolver a aplicação desktop utilizando Tkinter.

### 6.1 — Estrutura principal

- [ ] Criar `main.py`.
- [ ] Criar `interfaces/main_window.py`.
- [ ] Criar janela principal.
- [ ] Implementar navegação.
- [ ] Criar componentes reutilizáveis.
- [ ] Definir padrão visual.

### 6.2 — Telas

- [ ] Criar tela de produtos.
- [ ] Criar tela de estoque.
- [ ] Criar tela de movimentações.
- [ ] Criar tela de vendas.
- [ ] Criar tela de histórico.
- [ ] Criar tela de clientes.

### 6.3 — Integração

- [ ] Conectar tela de produtos ao Service.
- [ ] Conectar tela de estoque ao Service.
- [ ] Conectar tela de vendas ao Service.
- [ ] Implementar atualização das informações.
- [ ] Implementar mensagens de sucesso.
- [ ] Implementar mensagens de erro.
- [ ] Validar formulários.

**Critério de conclusão:**

Aplicação desktop funcional e integrada aos módulos de negócio.

---

# ETAPA 07 — Testes e estabilidade

**Objetivo:** Garantir funcionamento consistente e reduzir erros.

### 7.1 — Testes funcionais

- [ ] Testar cadastro de produtos.
- [ ] Testar movimentações.
- [ ] Testar vendas.
- [ ] Testar cancelamentos.
- [ ] Testar consultas.
- [ ] Testar persistência dos dados.

### 7.2 — Testes de integridade

- [ ] Verificar consistência do estoque.
- [ ] Verificar integridade das vendas.
- [ ] Testar operações simultâneas.
- [ ] Testar falhas de conexão.
- [ ] Verificar rollback.
- [ ] Verificar integridade referencial.

### 7.3 — Revisão

- [ ] Revisar arquitetura.
- [ ] Revisar organização dos arquivos.
- [ ] Revisar tratamento de exceções.
- [ ] Revisar segurança das configurações.
- [ ] Corrigir erros identificados.
- [ ] Atualizar documentação.

**Critério de conclusão:**

Primeira versão estável, testada e documentada.

---

# ETAPA 08 — Preparação para Home Lab

**Objetivo:** Preparar o sistema para integração com a infraestrutura principal.

### 8.1 — Arquitetura de comunicação

- [ ] Definir contrato de comunicação com a API.
- [ ] Definir endpoints necessários.
- [ ] Separar acesso local de acesso remoto.
- [ ] Preparar camada de comunicação HTTP.
- [ ] Preservar regras de negócio independentes da interface.

### 8.2 — Infraestrutura

- [ ] Preparar PostgreSQL na VM de banco.
- [ ] Preparar API na VM de produção.
- [ ] Configurar comunicação entre as VMs.
- [ ] Configurar firewall.
- [ ] Configurar credenciais de produção.
- [ ] Configurar acesso seguro.

### 8.3 — Versionamento e deploy

- [ ] Integrar ao Gitea.
- [ ] Definir estratégia de deploy.
- [ ] Configurar atualização da aplicação.
- [ ] Validar funcionamento remoto.
- [ ] Documentar implantação.

**Critério de conclusão:**

Sistema preparado para integração com a arquitetura Home Lab.

---

# Histórico de desenvolvimento

Utilizar esta seção para registrar as principais entregas e decisões do projeto.

| Data       | Etapa        | Descrição                                  |
| ---------- | ------------ | ------------------------------------------ |
| 04/12/2026 | Planejamento | Definição inicial do projeto e arquitetura |

---

# Observações

- Não avançar para uma nova etapa sem validar a anterior.
- Toda funcionalidade deverá possuir critérios de conclusão.
- As regras de negócio deverão permanecer fora das interfaces.
- As credenciais não deverão ser armazenadas diretamente no código.
- Operações críticas deverão possuir tratamento de erros e transações.
- A documentação deverá acompanhar a evolução do projeto.

**Status atual:** Estrutura inicial e configurações concluídas.

**Próxima atividade:** Revisar a documentação e iniciar a Etapa 02 — Banco de dados