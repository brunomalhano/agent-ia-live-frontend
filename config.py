# Configuração da API Agent IA usando variáveis de ambiente

import os
from dotenv import load_dotenv

# Carregar variáveis de ambiente do arquivo .env
load_dotenv()

# URL da API
API_URL = os.getenv("API_URL", "https://guruarchtech.azurewebsites.net/api/agent")

# Código de acesso da API
API_CODE = os.getenv("API_CODE", "")

# Timeout para requisições (em segundos)
REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "60"))

# Configurações da interface Streamlit
PAGE_TITLE = os.getenv("PAGE_TITLE", "Agent IA - Frontend")
PAGE_ICON = os.getenv("PAGE_ICON", "🤖")
LAYOUT = os.getenv("LAYOUT", "wide")

# Exemplos padrão para a interface
DEFAULT_EXAMPLES_STR = os.getenv(
    "DEFAULT_EXAMPLES", 
    "Chatbot de suporte usando IA generativa,Sistema de recomendação de produtos,Automatização de processo de vendas,Dashboard de análise de dados em tempo real,API REST para gerenciamento de usuários"
)
DEFAULT_EXAMPLES = [example.strip() for example in DEFAULT_EXAMPLES_STR.split(",")]