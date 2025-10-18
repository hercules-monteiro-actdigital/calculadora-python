#!/bin/bash
# Script de Upload para GitHub - Calculadora
echo "🚀 Fazendo upload da calculadora para o GitHub..."

# Verificar se o repositório remoto existe
if ! git remote get-url origin >/dev/null 2>&1; then
    echo "❌ Repositório remoto não configurado"
    echo "Execute primeiro: git remote add origin https://github.com/SEU_USUARIO/calculator.git"
    exit 1
fi

# Fazer upload
echo "📤 Enviando arquivos..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo "✅ Upload concluído com sucesso!"
    echo "🌐 Acesse: https://github.com/SEU_USUARIO/calculator"
else
    echo "❌ Erro no upload"
    exit 1
fi
