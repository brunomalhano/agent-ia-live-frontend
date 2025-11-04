# Agent IA - Frontend

Um frontend desenvolvido em Streamlit para consumir a API do Agent IA.

## 🚀 Funcionalidades

- Interface web intuitiva para interação com a API
- Suporte a análise crítica opcional
- Exibição formatada das respostas
- Download das respostas em formato JSON
- Exemplos pré-definidos para facilitar o uso
- Verificação de status da API

## 📋 Pré-requisitos

- Python 3.7 ou superior
- pip (gerenciador de pacotes do Python)

## 🛠️ Instalação

1. Clone ou baixe este repositório
2. Navegue até o diretório do projeto:
   ```bash
   cd agent-ia-live-frontend
   ```

3. Copie o arquivo de exemplo de variáveis de ambiente:
   ```bash
   cp .env.example .env
   ```

4. Edite o arquivo `.env` e configure suas variáveis:
   ```bash
   # Edite o arquivo .env com seus valores
   API_CODE=seu_codigo_da_api_aqui
   ```

5. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

## ▶️ Como executar

1. Execute o comando:
   ```bash
   streamlit run app.py
   ```

2. Abra seu navegador e acesse: `http://localhost:8501`

## 📱 Como usar

1. **Digite seu problema**: Descreva detalhadamente o problema que você gostaria de resolver
2. **Configure as opções**: Escolha se deseja usar análise crítica
3. **Envie a requisição**: Clique no botão "Enviar"
4. **Visualize o resultado**: A resposta será exibida em formato formatado e JSON raw
5. **Baixe se necessário**: Use o botão de download para salvar a resposta

## 🎯 Exemplos de uso

- Chatbot de suporte usando IA generativa
- Sistema de recomendação de produtos
- Automatização de processo de vendas
- Dashboard de análise de dados em tempo real
- API REST para gerenciamento de usuários

## ⚙️ Configuração das Variáveis de Ambiente

O projeto usa variáveis de ambiente para configuração. Todas as configurações estão no arquivo `.env`:

| Variável | Descrição | Valor Padrão |
|----------|-----------|--------------|
| `API_URL` | URL da API do Agent IA | `https://guruarchtech.azurewebsites.net/api/agent` |
| `API_CODE` | Código de acesso da API | *(obrigatório)* |
| `REQUEST_TIMEOUT` | Timeout das requisições (segundos) | `60` |
| `PAGE_TITLE` | Título da página Streamlit | `Agent IA - Frontend` |
| `PAGE_ICON` | Ícone da página | `🤖` |
| `LAYOUT` | Layout da página | `wide` |
| `DEFAULT_EXAMPLES` | Exemplos pré-definidos (separados por vírgula) | Ver `.env.example` |

### 🔐 Segurança

- O arquivo `.env` contém informações sensíveis e **não deve ser commitado**
- Use o arquivo `.env.example` como referência
- Em produção, configure as variáveis diretamente no ambiente

## 🔧 Configuração da API

A aplicação está configurada para usar a seguinte API:
- **URL**: `https://guruarchtech.azurewebsites.net/api/agent`
- **Código**: Incluído no código (pode ser alterado em `app.py`)

## 📁 Estrutura do projeto

```
agent-ia-live-frontend/
├── app.py              # Aplicação principal Streamlit
├── config.py           # Configurações usando variáveis de ambiente
├── demo.py             # Demonstração simples da API
├── test_api.py         # Script de teste completo da API
├── run.sh              # Script de instalação e execução
├── requirements.txt    # Dependências do Python
├── .env                # Variáveis de ambiente (não commitado)
├── .env.example        # Exemplo de variáveis de ambiente
├── .gitignore         # Arquivos ignorados pelo Git
└── README.md          # Este arquivo
```

## 🔧 Arquivos do projeto

### `app.py`
Aplicação principal do Streamlit com interface web completa.

### `config.py`
Arquivo de configuração centralizando:
- URL e código da API
- Timeout de requisições
- Configurações da interface
- Exemplos padrão

### `demo.py`
Script simples para demonstrar o uso básico da API:
```bash
python3 demo.py
```

### `test_api.py`
Script completo de teste com múltiplos casos de teste:
```bash
python3 test_api.py
```

## 🛡️ Tratamento de erros

A aplicação inclui tratamento para:
- Timeouts de requisição
- Erros de conexão
- Erros de resposta da API
- Validação de entrada

## 🎨 Interface

- **Layout responsivo**: Adaptado para diferentes tamanhos de tela
- **Sidebar informativa**: Status da API e instruções
- **Tabs organizadas**: Resposta formatada e JSON raw
- **Feedback visual**: Spinners, status e mensagens de erro

## 📝 Notas

- A API tem timeout configurado para 60 segundos
- As respostas são exibidas em formato JSON quando não estruturadas
- O status da API é verificado automaticamente na sidebar