#!/usr/bin/env python3
"""
Exemplo de teste da API do Agent IA
Este script demonstra como usar a API de forma programática
"""

import requests
import json
import sys
import os
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

# Usar configurações do arquivo .env
URL = os.getenv("API_URL", "https://guruarchtech.azurewebsites.net/api/agent")
CODE = os.getenv("API_CODE", "")
REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "60"))

def test_api(problem, critic=True):
    """
    Testa a API com um problema específico
    """
    print(f"🚀 Testando API com problema: {problem}")
    print(f"📊 Crítica habilitada: {critic}")
    print("-" * 50)
    
    # Payload
    payload = {
        "problem": problem,
        "critic": critic
    }
    
    try:
        # Fazer requisição
        print("⏳ Enviando requisição...")
        response = requests.post(
            f"{URL}?code={CODE}",
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=REQUEST_TIMEOUT
        )
        
        # Verificar resposta
        print(f"📋 Status Code: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Sucesso!")
            print("\n🔍 Resposta:")
            print(json.dumps(result, indent=2, ensure_ascii=False))
            return result
        else:
            print(f"❌ Erro: {response.status_code}")
            print(f"📝 Mensagem: {response.text}")
            return None
            
    except requests.exceptions.Timeout:
        print("⏰ Timeout: A requisição demorou muito para responder")
        return None
    except requests.exceptions.ConnectionError:
        print("🌐 Erro de conexão: Verifique sua internet")
        return None
    except Exception as e:
        print(f"💥 Erro inesperado: {str(e)}")
        return None

def main():
    """
    Função principal para testes
    """
    print("🤖 Agent IA - Teste da API")
    print("=" * 50)
    
    # Exemplos de teste
    test_cases = [
        {
            "problem": "Chatbot de suporte usando IA generativa",
            "critic": True
        },
        {
            "problem": "Sistema de recomendação de produtos para e-commerce",
            "critic": True
        },
        {
            "problem": "API REST para gerenciamento de usuários com autenticação JWT",
            "critic": False
        }
    ]
    
    # Executar testes
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n🧪 Teste {i}/{len(test_cases)}")
        result = test_api(**test_case)
        
        if result:
            print("✅ Teste concluído com sucesso")
        else:
            print("❌ Teste falhou")
        
        # Pausa entre testes
        if i < len(test_cases):
            print("\n" + "="*30)
            input("Pressione Enter para continuar...")
    
    print("\n🏁 Todos os testes concluídos!")

if __name__ == "__main__":
    main()