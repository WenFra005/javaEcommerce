# javaEcommerce - Projeto pessoal de E-commerce

[![CI](https://github.com/WenFra005/javaEcommerce/actions/workflows/maven.yml/badge.svg?style=flat-square)](https://github.com/WenFra005/javaEcommerce/actions/workflows/maven.yml)
[![Codacy Badge](https://app.codacy.com/project/badge/Grade/2068ac436fd84e63ae32419224919d4a)](https://app.codacy.com/gh/WenFra005/javaEcommerce/dashboard?utm_source=gh&utm_medium=referral&utm_content=&utm_campaign=Badge_grade)
[![Codacy Badge](https://app.codacy.com/project/badge/Coverage/2068ac436fd84e63ae32419224919d4a)](https://app.codacy.com/gh/WenFra005/javaEcommerce/dashboard?utm_source=gh&utm_medium=referral&utm_content=&utm_campaign=Badge_coverage)

## 🚧 Status do projeto

> ⚠️ **Este projeto está em desenvolvimento**.
> Novas funcionalidades, melhorias e correções estão sendo implementados incrementalmente. Nem todos os microsserviços descritos na arquitetura estão completamente funcionais neste momento.

## Sobre o Projeto

O **javaEcommerce** é uma plataforma de e-commerce baseada em microsserviços, projetada para ser escalável, resiliente e de fácil manutenção. Este repositório é o **monorepositório** que conterá todos os serviços da plataforma, iniciando pelo serviço de Usuários.

O planejamento arquitetural foi baseado no modelo C4, que define contextos e contêineres para garantir uma visão macro e micro do sistema. Os diagramas abaixo ilustram a estrutura planejada e a evolução do projeto.

## Arquitetura do Sistema

### Contexto do Sistema (Nível 1)

Diagrama mostrando as interações entre o sistema de e-commerce e os atores externos (cliente, administradores, fornecedores) e sistemas (gateway de pagamento, transportadora, API de CEP, serviço de e-mail).

![Diagrama de Contexto do Sistema (Nível 1)](https://cdn.jsdelivr.net/gh/WenFra005/javaEcommerce@dev/docs/diagrams/C4_model_diagrama-Level1-Diagrama_de_contexto.drawio.svg)

### Contêineres (Nível 2)

Diagrama detalhando os microsserviços, banco de dados, API Gateway e message broker que compõem a plataforma.

![Diagrama de Contêineres (Nível 2)](https://cdn.jsdelivr.net/gh/WenFra005/javaEcommerce@dev/docs/diagrams/C4_model_diagrama-Level2-Diagrama_de_containers.drawio.svg)

## Tecnologias utilizadas

| Camada              | Tecnologia                                                                                                         |
|---------------------|--------------------------------------------------------------------------------------------------------------------|
| **Linguagem**       | ![Tech](https://skillicons.vercel.app/api/svg?i=java&t=Dark)                                                       |
| **Framework**       | ![Tech](https://simpleicons.dev/icons?icons=springboot,spring&theme=dark)                                          |
| **Segurança**       | ![Tech](https://simpleicons.dev/icons?icons=springsecurity&theme=dark)                                             |
| **Persistência**    | ![Tech](https://skillicons.vercel.app/api/svg?i=hibernate&t=Dark)                                                  |
| **Banco de Dados**  | ![Tech](https://skillicons.vercel.app/api/svg?i=postgresql&t=Dark)                                                 |
| **Migrações**       | ![Tech](https://simpleicons.dev/icons?icons=flyway&theme=dark)                                                     |
| **Documentação**    | ![Tech](https://simpleicons.dev/icons?icons=swagger&theme=dark)                                                    |
| **Testes**          | ![Tech](https://simpleicons.dev/icons?icons=junit5&theme=dark)                                                     |
| **CI/CD**           | ![Tech](https://skillicons.vercel.app/api/svg?i=githubactions&t=Dark)                                              |
| **Containerização** | ![Tech](https://skillicons.vercel.app/api/svg?i=docker&t=Dark)                                                     |

## O que já foi implementado (Fase 1)

- [x] **Serviço de usuários**
  - [x] Cadastro de Pessoa Física (PF) e Pessoa Jurídica (PJ)
  - [x] Autenticação JWT (access + refresh token com rotação)
  - [x] Logout (revogação de tokens)
  - [x] Controle de perfis (`ADMIN`, `CLIENTE`, `VENDEDOR`, `FORNECEDOR`)
  - [x] Atualização e deleção de contas
  - [x] Validação de CPF/CNPJ (`@CPF` / `@CNPJ`)
- [x] **Testes**
  - [x] Testes unitários e de integração (repositórios, serviços, controllers)
  - [x] Testcontainers com PostgreSQL real
  - [x] Cobertura de testes monitorada no Codacy
- [x] **CI/CD**
  - [x] GitHub Actions (build, testes, análise)
  - [x] Codacy (qualidade de código)
  - [x] CodeQL (segurança)
- [x] **Infraestrutura**
  - [x] Dockerização do serviço (imagem otimizada com `jlink`)
  - [x] Docker Compose (aplicação + PostgreSQL)
  - [x] Documentação Swagger/OpenAPI

## Planejamento e Roteiro de Desenvolvimento

### Fase 1 - Fundação (✅️ Concluído)

- [x] Estruturação do monorepositório
- [x] Implementação do Serviço de Usuários
- [x] Autenticação JWT com refresh token
- [x] Testes automatizados
- [x] Dockerização
- [x] CI/CD com Codacy e CodeQL

### Fase 2 - Produtos e Catálogo (📝 Planejado)

- [ ] Implementação do Serviço de Produtos
- [ ] CRUD de produtos, categorias e estoque
- [ ] Integração com API de CEP para cálculo de frete

### Fase 3 - Pedidos e Pagamentos (📝 Planejado)

- [ ] Implementação do Serviço de Pedidos
- [ ] Implementação do Serviço de Pagamentos
- [ ] Integração com gateway de pagamento
- [ ] Webhooks para atualização de status

### Fase 4 - Notificações e Comunicação (📝 Planejado)

- [ ] Implementação do Serviço de Notificações
- [ ] Integração com serviço de e-mail/SMS
- [ ] Message Broker (RabbitMQ) para eventos assíncronos

### Fase 5 - Infraestrutura (📝 Planejado)

- [ ] API Gateway (Spring Cloud Gateway)
- [ ] Orquestração com Docker Compose
- [ ] Configuração de logs estruturados
- [ ] Monitoramento (Prometheus + Grafana)

## Como executar o projeto

### Pré-requisitos

- **Java 25** (ou superior)
- **Maven 3.9+**
- **Docker** e **Docker Compose**
- **PostgreSQL 15+** (o Docker Compose sobe automaticamente)

### Passo a passo

1. **Clone o repositório:**

   ```bash
   git clone https://github.com/WenFra005/javaEcommerce.git
   cd javaEcommerce
   ```

2. **Configure as variáveis de ambiente** (crie um arquivo `.env` na raiz do projeto ou coloque no arquivo `launch.json` se estiver usando o VS Code):

   ```properties
   USER_DB=user
   PASSWORD_DB=password
   NAME_DB=ecommerce
   DB_PORT=5433
   APP_PORT=8080
   SPRING_JPA_SHOW_SQL=false

   # JWT
   # Use uma chave aleatória com pelo menos 32 bytes em ambientes reais.
   JWT_SECRET=<gere-uma-chave-secreta-forte>
   JWT_EXPIRATION_MS=900000
   JWT_REFRESH_EXPIRATION_MS=604800000

   # Admin
   ADMIN_EMAIL=admin@email.com
   ADMIN_PASSWORD=<defina-uma-senha-forte>
   ```

   Os valores acima são apenas placeholders. Nunca use credenciais de exemplo
   em ambientes de produção nem versiona arquivos `.env`.

3. **Suba o ambiente com Docker Compose:**

    ```bash
    docker compose up -d
    ```

4. **Acesse a documentação Swagger:**

   - **Swagger UI:** `http://localhost:8080/swagger-ui/index.html`
   - **OpenAPI JSON:** `http://localhost:8080/v3/api-docs`
  
## Como executar os testes

```bash
# Executar todos os testes
cd user-service
./mvnw clean verify

# Executar apenas testes unitários
./mvnw test

# Gerar relatório de cobertura (JaCoCo)
./mvnw clean test jacoco:report
# Abra target/site/jacoco/index.html
```

Se estiver usando a IDE VS Code, você pode utilizar a aba de testes onde a própria IDE executará os testes e exibir um relatório de cobertura de forma automática e nativa.

### Publicar uma release com Release Please

No GitHub, abra **Actions > Release Please > Run workflow** e selecione a branch `main`. O workflow cria uma PR com as atualizações do changelog e da versão Maven, aguarda os checks e solicita o merge automático. Após o merge, cria a tag e a GitHub Release. As proteções e aprovações configuradas para `main` continuam sendo respeitadas.

O workflow não é executado em pushes comuns. Habilite o auto-merge no repositório e configure o secret `RELEASE_TOKEN` com permissões para atualizar conteúdo e pull requests; esse token também permite que os checks e a etapa de publicação sejam executados.

### Simular a preparação de uma release pelo fluxo legado

Com o [`act`](https://github.com/nektos/act) instalado, defina `GITHUB_TOKEN` no ambiente com um token fine-grained de somente leitura (`Contents: read`) para este repositório e execute na raiz:

```bash
act workflow_dispatch \
  -W .github/workflows/prepare-release.yml \
  -j prepare \
  --input version=0.1.0 \
  --input dry_run=true \
  --secret GITHUB_TOKEN="$GITHUB_TOKEN"
```

Com `dry_run=true`, o workflow não envia a branch nem cria a pull request. Ele ainda consulta o remoto para verificar referências e pode consultar a API do GitHub ao gerar o changelog. Para evitar alterações no checkout local, faça a simulação em um clone descartável.

Para executar uma release real, configure o secret de repositório `RELEASE_TOKEN` com um token que tenha acesso ao repositório e permissão `Pull requests: write`. O token padrão do GitHub Actions pode enviar a branch, mas não consegue criar a pull request quando a opção de permitir que o Actions crie pull requests está desabilitada nas configurações do repositório.

## Como Contribuir

Contribuições são bem-vindas.

1. **Abra uma issue** descrevendo o que pretende fazer (bug fix, feature, etc.).
2. **Faça um fork** do repositório.
3. **Crie uma branch** com um nome descritivo:

   ```bash
   git checkout -b feat/minha-feature/seu-usuário
   ```

4. **Siga o padrão de commits** ([Conventional Commits](https://www.conventionalcommits.org/)) ([Conventional Commits PT-BT](https://github.com/iuricode/padroes-de-commits)):

    ```bash
    git commit -m "feat: adiciona endpoint para buscar PF por CPF"
    ```

5. **Abra um Pull Request** seguindo o template disponível.

### Diretrizes

- ✅ Testes devem passar (`mvn clean verify`).
- ✅ Quality Gate do Codacy deve estar verde.
- ✅ Código deve seguir as boas práticas do projeto.
- ✅ Documentação deve ser atualizada quando necessário.
  
## Licença

Este projeto está sob a licença MIT - veja o arquivo [LICENSE](LICENSE) para mais detalhes
