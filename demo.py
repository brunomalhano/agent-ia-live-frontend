#!/usr/bin/env python3
"""
Demonstração da API Agent IA
Exemplo simples de como consumir a API
"""

import requests
import json
import os
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

def demo_api():
    """
    Demonstração simples da API
    """
    print("🤖 Demonstração da API Agent IA")
    print("=" * 40)
    
    # Configuração do .env
    url = os.getenv("API_URL", "https://guruarchtech.azurewebsites.net/api/agent")
    code = os.getenv("API_CODE", "")
    
    # Problema de exemplo
    problem = "Chatbot de suporte usando IA generativa"
    
    # Payload
    payload = {
        "problem": problem,
        "critic": True
    }
    
    print(f"📝 Problema: {problem}")
    print(f"🔧 Crítica habilitada: {payload['critic']}")
    print("-" * 40)
    
    try:
        print("⏳ Enviando requisição para a API...")
        
        # Fazer requisição
        response = requests.post(
            f"{url}?code={code}",
            json=payload,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"📊 Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Sucesso!")
            print("\n🔍 Resposta:")
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            print(f"❌ Erro: {response.text}")
            
    except Exception as e:
        print(f"💥 Erro: {str(e)}")

if __name__ == "__main__":
    demo_api()