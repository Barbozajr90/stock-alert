# StockAlert 

Automação de monitoramento de ativos financeiros da B3 com Python e notificações via Telegram.

## 1. Sobre o Projeto e Problema Resolvido

Acompanhar constantemente as oscilações do mercado financeiro pode exigir tempo e atenção, principalmente quando há diversos ativos sendo monitorados simultaneamente.

O StockAlert surgiu com o objetivo de automatizar esse acompanhamento, reduzindo a necessidade de consultas manuais aos preços dos ativos e permitindo que o usuário receba notificações quando determinados valores ou condições forem atingidos.

### Problema

- Necessidade de consultar manualmente os preços dos ativos.
- Dificuldade de acompanhar múltiplos ativos simultaneamente.
- Possibilidade de perder oportunidades por falta de monitoramento contínuo.

### Solução

Uma aplicação desenvolvida em Python que consulta periodicamente os preços dos ativos, compara os valores com condições previamente configuradas e envia notificações automáticas pelo Telegram.

## 2. Arquitetura e Fluxo de Funcionamento

O StockAlert trabalha através de um ciclo contínuo de coleta, processamento e envio de informações.

### Fluxo da automação

1. **Monitoramento:** a aplicação inicia um ciclo de verificação a cada 60 segundos.
2. **Coleta de dados:** consulta os preços dos ativos utilizando a biblioteca `yfinance`.
3. **Processamento:** compara os preços obtidos com os valores-alvo e as condições configuradas.
4. **Controle de notificações:** utiliza um conjunto (`set`) para registrar os ativos que já dispararam alertas, evitando notificações repetidas enquanto a condição permanecer verdadeira.
5. **Notificação:** quando uma condição é atingida, uma mensagem é enviada ao usuário através do Telegram.

### Diagrama de funcionamento

```mermaid
flowchart TD
    A[Início da aplicação] --> B[Consultar preço do ativo]
    B --> C{Consulta bem-sucedida?}
    C -->|Não| D[Exibir erro no terminal]
    D --> I[Próximo ativo]
    C -->|Sim| E[Comparar preço com alvo]
    E --> F{Condição atingida?}
    F -->|Sim| G{Já foi notificado?}
    G -->|Não| H[Enviar alerta pelo Telegram]
    H --> J[Registrar ticker no set]
    G -->|Sim| I
    F -->|Não| K[Remover ticker do set]
    J --> I
    K --> I
    I --> L{Todos os ativos verificados?}
    L -->|Não| B
    L -->|Sim| M[Aguardar 60 segundos]
    M --> B
```

## 3. Tecnologias e APIs Utilizadas

| Tecnologia | Utilização |
|---|---|
| Python | Linguagem de programação utilizada no desenvolvimento |
| yfinance | Consulta de informações e preços dos ativos financeiros |
| Requests | Realização de requisições HTTP |
| python-dotenv | Gerenciamento de variáveis de ambiente |
| Telegram Bot API | Envio de notificações automáticas |
| Git | Controle de versão |
| GitHub | Hospedagem do código e documentação |

### Protocolos

- **HTTP/HTTPS:** comunicação com serviços externos e integração com a API do Telegram.

## 4. Pré-requisitos e Como Executar

### Pré-requisitos

- Python 3 instalado.
- Git instalado.
- Conta no Telegram.
- Bot criado através do BotFather.
- Token do bot e Chat ID.

### 1. Clonar o repositório

```bash
git clone https://github.com/Barbozajr90/stock-alert.git
```

Entrar no diretório do projeto:

```bash
cd stock-alert
```

### 2. Criar um ambiente virtual

```bash
python3 -m venv .venv
```

Ativar o ambiente virtual no Linux:

```bash
source .venv/bin/activate
```

### 3. Instalar as dependências

```bash
pip install yfinance requests python-dotenv
```

### 4. Configurar as variáveis de ambiente

Criar um arquivo `.env` na raiz do projeto, utilizando o arquivo `.env.example` como modelo.

Configurar as seguintes variáveis:

```dotenv
TELEGRAM_TOKEN=seu_token_do_telegram
TELEGRAM_CHAT_ID=seu_chat_id
```

Substitua os valores de exemplo pelas suas próprias credenciais.

> **Segurança:** O arquivo `.env` contém informações sensíveis e não deve ser compartilhado nem enviado ao GitHub.

### 5. Executar a aplicação

```bash
python3 main.py
```

A aplicação iniciará o monitoramento dos ativos configurados e realizará novas consultas a cada 60 segundos.

## 5. Demonstração (Resultados)

Nesta seção serão apresentados registros reais da execução da automação.

### Notificação recebida no Telegram

*Captura de tela da notificação enviada pelo StockAlert.*

<!-- Inserir captura de tela do Telegram -->

### Monitoramento pelo terminal

*Captura de tela da execução do programa e consulta dos preços.*

<!-- Inserir captura de tela do terminal -->

### Resultados

- Monitoramento automatizado de múltiplos ativos.
- Verificação periódica de condições de preço.
- Envio de notificações pelo Telegram.
- Prevenção de alertas duplicados enquanto a condição permanece atingida.

## 6. Melhorias Futuras (Roadmap)

- **Persistência de dados:** implementar um banco de dados para armazenar histórico de preços, alertas disparados, compras e vendas.
- **Interface amigável:** desenvolver um painel para cadastrar ativos, configurar preços-alvo e acompanhar os alertas em uma tela amigável.
- **Confiabilidade e monitoramento:** implementar logs estruturados, tratamento específico de falhas e mecanismos de recuperação das integrações externas.

---

Desenvolvido por **José Barboza**.

Projeto acadêmico e de portfólio voltado à programação, automação e integração de APIs.