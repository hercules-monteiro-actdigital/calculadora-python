#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de Upload para GitHub - Calculadora Melhorada
Prepara todos os arquivos para upload manual ao GitHub
"""

import os
import subprocess
import sys
import webbrowser
from pathlib import Path

def verificar_arquivos():
    """Verifica se todos os arquivos estão presentes"""
    arquivos_necessarios = [
        'calculator_fixed.py',
        'calculator.py', 
        'calculator_test.py',
        'demo_calculator.py',
        'COMO_USAR.md',
        'README.md',
        'requirements.txt',
        'LICENSE',
        '.gitignore',
        'install.py',
        'setup_github.py'
    ]
    
    print("Verificando arquivos...")
    arquivos_faltando = []
    for arquivo in arquivos_necessarios:
        if os.path.exists(arquivo):
            print(f"OK - {arquivo}")
        else:
            arquivos_faltando.append(arquivo)
            print(f"ERRO - {arquivo}")
    
    if arquivos_faltando:
        print(f"\nERRO: {len(arquivos_faltando)} arquivo(s) faltando")
        return False
    
    print(f"\nOK: Todos os {len(arquivos_necessarios)} arquivos estao presentes!")
    return True

def configurar_git():
    """Configura o repositório Git"""
    print("\nConfigurando Git...")
    
    try:
        # Inicializar Git se não existir
        if not os.path.exists('.git'):
            subprocess.run(['git', 'init'], check=True)
            print("OK - Git inicializado")
        
        # Adicionar todos os arquivos
        subprocess.run(['git', 'add', '.'], check=True)
        print("OK - Arquivos adicionados ao Git")
        
        # Fazer commit
        subprocess.run([
            'git', 'commit', '-m', 
            'Initial commit: Calculadora Melhorada com interface otimizada'
        ], check=True)
        print("OK - Commit criado")
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"ERRO no Git: {e}")
        return False
    except Exception as e:
        print(f"ERRO: {e}")
        return False

def mostrar_instrucoes_github():
    """Mostra instruções para criar o repositório no GitHub"""
    print("\n" + "=" * 60)
    print("    CRIAR REPOSITÓRIO 'calculator' NO GITHUB")
    print("=" * 60)
    
    print("\n🌐 PASSO 1: Criar Repositório")
    print("1. Acesse: https://github.com/new")
    print("2. Nome do repositório: calculator")
    print("3. Descrição: Calculadora Python com interface melhorada e operações matemáticas avançadas")
    print("4. ✅ Public (repositório público)")
    print("5. ❌ NÃO marque 'Add a README file'")
    print("6. ❌ NÃO marque 'Add .gitignore'") 
    print("7. ❌ NÃO marque 'Choose a license'")
    print("8. Clique em 'Create repository'")
    
    print("\n🔗 PASSO 2: Conectar ao Repositório")
    print("Após criar, execute os comandos que aparecerão:")
    print("git remote add origin https://github.com/SEU_USUARIO/calculator.git")
    print("git branch -M main")
    print("git push -u origin main")
    
    print("\n📋 PASSO 3: Verificar Upload")
    print("Acesse: https://github.com/SEU_USUARIO/calculator")
    print("Verifique se todos os arquivos estão lá")
    
    # Perguntar se quer abrir o GitHub
    try:
        resposta = input("\n🌐 Abrir GitHub automaticamente? (s/n): ").lower().strip()
        if resposta in ['s', 'sim', 'y', 'yes']:
            webbrowser.open('https://github.com/new')
            print("✅ GitHub aberto no navegador")
    except KeyboardInterrupt:
        print("\n⚠️  Operação cancelada")

def criar_script_upload():
    """Cria um script para facilitar o upload"""
    script_content = '''#!/bin/bash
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
'''
    
    with open('upload.sh', 'w', encoding='utf-8') as f:
        f.write(script_content)
    
    # Tornar executável no Linux/Mac
    if os.name != 'nt':
        os.chmod('upload.sh', 0o755)
    
    print("OK - Script de upload criado: upload.sh")

def main():
    """Função principal"""
    print("=" * 60)
    print("    UPLOAD PARA GITHUB - CALCULADORA")
    print("=" * 60)
    
    # Verificar arquivos
    if not verificar_arquivos():
        print("\nERRO: Configure os arquivos antes de continuar")
        return False
    
    # Configurar Git
    if not configurar_git():
        print("\nERRO: Erro na configuracao do Git")
        return False
    
    # Criar script de upload
    criar_script_upload()
    
    # Mostrar instruções
    mostrar_instrucoes_github()
    
    print("\n" + "=" * 60)
    print("    CONFIGURAÇÃO CONCLUÍDA!")
    print("=" * 60)
    print("\nSUCESSO: Seu projeto esta pronto para upload!")
    print("Siga as instrucoes acima para criar o repositorio 'calculator'")
    print("Use o script 'upload.sh' para facilitar o processo")
    
    return True

if __name__ == "__main__":
    try:
        sucesso = main()
        if not sucesso:
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\nUpload cancelado pelo usuário.")
        sys.exit(1)
    except Exception as e:
        print(f"\nERRO inesperado: {e}")
        sys.exit(1)
