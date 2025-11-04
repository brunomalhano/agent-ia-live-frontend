import streamlit as st
import requests
import json
import time
import os
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

# Configurações da API
API_URL = os.getenv("API_URL", "https://guruarchtech.azurewebsites.net/api/agent")
API_CODE = os.getenv("API_CODE", "")
REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "60"))

# Configurações da interface
PAGE_TITLE = os.getenv("PAGE_TITLE", "Agent IA - Frontend")
PAGE_ICON = os.getenv("PAGE_ICON", "🤖")
LAYOUT = os.getenv("LAYOUT", "wide")

# Exemplos padrão
DEFAULT_EXAMPLES_STR = os.getenv(
    "DEFAULT_EXAMPLES", 
    "Chatbot de suporte usando IA generativa,Sistema de recomendação de produtos,Automatização de processo de vendas,Dashboard de análise de dados em tempo real,API REST para gerenciamento de usuários"
)
DEFAULT_EXAMPLES = [example.strip() for example in DEFAULT_EXAMPLES_STR.split(",")]

# Configuração da página
st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout=LAYOUT,
    initial_sidebar_state="expanded"
)

def call_agent_api(problem, critic=True):
    """
    Chama a API do agente com o problema fornecido
    """
    payload = {
        "problem": problem,
        "critic": critic
    }
    
    try:
        with st.spinner("Processando sua solicitação..."):
            response = requests.post(
                f"{API_URL}?code={API_CODE}",
                json=payload,
                headers={"Content-Type": "application/json"},
                timeout=REQUEST_TIMEOUT  # timeout configurável
            )
            
        if response.status_code == 200:
            return response.json(), None
        else:
            return None, f"Erro {response.status_code}: {response.text}"
            
    except requests.exceptions.Timeout:
        return None, "Timeout: A requisição demorou muito para responder"
    except requests.exceptions.ConnectionError:
        return None, "Erro de conexão: Verifique sua internet"
    except Exception as e:
        return None, f"Erro inesperado: {str(e)}"

def format_response(response_data):
    """
    Formata a resposta da API para exibição
    """
    if isinstance(response_data, dict):
        return json.dumps(response_data, indent=2, ensure_ascii=False)
    return str(response_data)

# Interface principal
st.title(f"{PAGE_ICON} {PAGE_TITLE}")
st.markdown("---")

# Sidebar com informações
with st.sidebar:
    st.header("ℹ️ Informações")
    st.markdown("""
    Este frontend consome uma API de agente de IA que pode ajudar com diversos problemas e soluções.
    
    **Como usar:**
    1. Digite seu problema no campo de texto
    2. Escolha se deseja usar crítica
    3. Clique em "Enviar"
    """)
    
    st.markdown("---")
    st.markdown("**Status da API:**")
    
    # Botão para verificar status da API
    if st.button("🔍 Verificar Status", key="check_api_status"):
        try:
            # Fazer um POST básico para verificar se a API responde
            test_payload = {
                "problem": "health check",
                "critic": False
            }
            
            with st.spinner("Verificando API..."):
                health_check = requests.post(
                    f"{API_URL}?code={API_CODE}",
                    json=test_payload,
                    headers={"Content-Type": "application/json"},
                    timeout=10
                )
                
            if health_check.status_code == 200:
                st.success("✅ API Online e funcionando")
            elif health_check.status_code in [400, 401, 403]:
                st.warning("⚠️ API com problemas de autenticação")
            else:
                st.warning(f"⚠️ API respondeu com status {health_check.status_code}")
                
        except requests.exceptions.Timeout:
            st.error("❌ API Timeout - Sem resposta em 10s")
        except requests.exceptions.ConnectionError:
            st.error("❌ API Offline - Erro de conexão")
        except Exception as e:
            st.error(f"❌ Erro: {str(e)[:50]}...")
    else:
        st.info("🟡 Clique para verificar o status da API")

# Área principal
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📝 Descreva seu problema")
    
    # Campo de entrada do problema
    problem = st.text_area(
        "Problema:",
        height=150,
        placeholder="Ex: Chatbot de suporte usando IA generativa",
        help="Descreva detalhadamente o problema que você gostaria de resolver"
    )

with col2:
    st.subheader("⚙️ Configurações")
    
    # Opção de crítica
    critic = st.checkbox(
        "Usar crítica",
        value=True,
        help="Habilita análise crítica da solução proposta"
    )
    
    # Botão de envio
    st.markdown("<br>", unsafe_allow_html=True)
    submit_button = st.button(
        "🚀 Enviar",
        type="primary",
        use_container_width=True,
        disabled=not problem.strip()
    )

# Processamento da requisição
if submit_button and problem.strip():
    st.markdown("---")
    st.subheader("📊 Resultado")
    
    # Chamar a API
    result, error = call_agent_api(problem, critic)
    
    if error:
        st.error(f"❌ Erro: {error}")
    else:
        # Exibir resultado em abas
        tab1, tab2 = st.tabs(["📋 Resposta Formatada", "🔧 JSON Raw"])
        
        with tab1:
            # Tentar extrair campos específicos se existirem
            if isinstance(result, dict):
                if "solution" in result:
                    st.markdown("**💡 Solução:**")
                    st.write(result["solution"])
                
                if "analysis" in result:
                    st.markdown("**🔍 Análise:**")
                    st.write(result["analysis"])
                
                if "recommendations" in result:
                    st.markdown("**📝 Recomendações:**")
                    st.write(result["recommendations"])
                
                # Exibir outros campos se existirem
                for key, value in result.items():
                    if key not in ["solution", "analysis", "recommendations"]:
                        st.markdown(f"**{key.title()}:**")
                        st.write(value)
            else:
                st.write(result)
        
        with tab2:
            st.code(format_response(result), language="json")
        
        # Opção de download
        st.download_button(
            label="💾 Baixar resposta (JSON)",
            data=format_response(result),
            file_name=f"agent_response_{int(time.time())}.json",
            mime="application/json"
        )

# Exemplos
st.markdown("---")
st.subheader("💡 Exemplos de uso")

examples = DEFAULT_EXAMPLES

cols = st.columns(len(examples))
for i, example in enumerate(examples):
    with cols[i]:
        if st.button(example, key=f"example_{i}", use_container_width=True):
            st.rerun()

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #666;'>"
    "🤖 Agent IA Frontend - Desenvolvido com Streamlit"
    "</div>",
    unsafe_allow_html=True
)