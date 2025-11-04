#!/bin/bash

# Script de instalação e execução do Agent IA Frontend

echo "🤖 Agent IA Frontend - Instalação"
echo "=================================="

# Verificar se o Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 não encontrado. Por favor, instale o Python 3.7 ou superior."
    exit 1
fi

echo "✅ Python 3 encontrado"

# Instalar dependências
echo "📦 Instalando dependências..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Dependências instaladas com sucesso"
else
    echo "❌ Erro ao instalar dependências"
    exit 1
fi

# Executar aplicação
echo "🚀 Iniciando aplicação Streamlit..."
echo "📝 A aplicação será aberta em: http://localhost:8501"
echo "⚠️  Pressione Ctrl+C para parar a aplicação"
echo ""

python3 -m streamlit run app.py