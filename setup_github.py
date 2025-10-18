#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de Configuração para GitHub - Calculadora Melhorada
Automatiza a criação do repositório Git e prepara para upload
"""

import os
import subprocess
import sys
import webbrowser
from pathlib import Path

def verificar_git():
    """Verifica se o Git está instalado"""
    try:
        resultado = subprocess.run(['git', '--version'], capture_output=True, text=True)
        if resultado.returncode == 0:
            print(f"✅ Git encontrado: {resultado.stdout.strip()}")
            return True
        else:
            print("❌ Git não encontrado")
            return False
    except FileNotFoundError:
        print("❌ Git não está instalado")
        print("   Instale em: https://git-scm.com/downloads")
        return False

def inicializar_git():
    """Inicializa o repositório Git"""
    try:
        # Verificar se já é um repositório Git
        if os.path.exists('.git'):
            print("✅ Repositório Git já inicializado")
            return True
        
        # Inicializar repositório
        resultado = subprocess.run(['git', 'init'], capture_output=True, text=True)
        if resultado.returncode == 0:
            print("✅ Repositório Git inicializado")
            return True
        else:
            print(f"❌ Erro ao inicializar Git: {resultado.stderr}")
            return False
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def configurar_git():
    """Configura o Git com informações do usuário"""
    print("\n🔧 Configuração do Git")
    print("=" * 40)
    
    # Verificar configuração atual
    try:
        nome = subprocess.run(['git', 'config', 'user.name'], capture_output=True, text=True)
        email = subprocess.run(['git', 'config', 'user.email'], capture_output=True, text=True)
        
        if nome.stdout.strip() and email.stdout.strip():
            print(f"✅ Nome: {nome.stdout.strip()}")
            print(f"✅ Email: {email.stdout.strip()}")
            return True
        else:
            print("⚠️  Configuração do Git não encontrada")
            print("   Execute os comandos abaixo:")
            print("   git config --global user.name 'Seu Nome'")
            print("   git config --global user.email 'seu@email.com'")
            return False
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def adicionar_arquivos():
    """Adiciona todos os arquivos ao Git"""
    try:
        # Adicionar todos os arquivos
        resultado = subprocess.run(['git', 'add', '.'], capture_output=True, text=True)
        if resultado.returncode == 0:
            print("✅ Arquivos adicionados ao Git")
            return True
        else:
            print(f"❌ Erro ao adicionar arquivos: {resultado.stderr}")
            return False
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def fazer_commit():
    """Faz o primeiro commit"""
    try:
        resultado = subprocess.run([
            'git', 'commit', '-m', 
            'Initial commit: Calculadora Melhorada com interface otimizada'
        ], capture_output=True, text=True)
        
        if resultado.returncode == 0:
            print("✅ Commit inicial criado")
            return True
        else:
            print(f"❌ Erro no commit: {resultado.stderr}")
            return False
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def mostrar_instrucoes():
    """Mostra instruções para criar o repositório no GitHub"""
    print("\n" + "=" * 60)
    print("    PRÓXIMOS PASSOS - CRIAR REPOSITÓRIO NO GITHUB")
    print("=" * 60)
    
    print("\n1. 🌐 Acesse: https://github.com/new")
    print("2. 📝 Preencha os dados:")
    print("   - Repository name: calculadora-melhorada")
    print("   - Description: Calculadora Python com interface melhorada")
    print("   - ✅ Public (repositório público)")
    print("   - ❌ NÃO marque 'Add a README file'")
    print("   - ❌ NÃO marque 'Add .gitignore'")
    print("   - ❌ NÃO marque 'Choose a license'")
    print("3. 🚀 Clique em 'Create repository'")
    
    print("\n4. 🔗 Após criar, execute os comandos que aparecerão:")
    print("   git remote add origin https://github.com/SEU_USUARIO/calculadora-melhorada.git")
    print("   git branch -M main")
    print("   git push -u origin main")
    
    print("\n5. 📋 Ou use o script automático:")
    print("   python upload_github.py")
    
    # Perguntar se quer abrir o GitHub
    try:
        resposta = input("\n🌐 Abrir GitHub automaticamente? (s/n): ").lower().strip()
        if resposta in ['s', 'sim', 'y', 'yes']:
            webbrowser.open('https://github.com/new')
            print("✅ GitHub aberto no navegador")
    except KeyboardInterrupt:
        print("\n⚠️  Operação cancelada")

def verificar_arquivos():
    """Verifica se todos os arquivos necessários estão presentes"""
    arquivos_necessarios = [
        'calculator_fixed.py',
        'calculator_test.py',
        'demo_calculator.py',
        'README.md',
        'COMO_USAR.md',
        'requirements.txt',
        'LICENSE',
        '.gitignore'
    ]
    
    arquivos_faltando = []
    for arquivo in arquivos_necessarios:
        if not os.path.exists(arquivo):
            arquivos_faltando.append(arquivo)
    
    if arquivos_faltando:
        print("❌ Arquivos faltando:")
        for arquivo in arquivos_faltando:
            print(f"   - {arquivo}")
        return False
    
    print("✅ Todos os arquivos necessários estão presentes")
    return True

def main():
    """Função principal"""
    print("=" * 60)
    print("    CONFIGURAÇÃO GIT - CALCULADORA MELHORADA")
    print("=" * 60)
    
    # Verificações
    if not verificar_arquivos():
        print("\n❌ Configure os arquivos antes de continuar")
        return False
    
    if not verificar_git():
        print("\n❌ Instale o Git primeiro")
        return False
    
    if not configurar_git():
        print("\n❌ Configure o Git primeiro")
        return False
    
    # Configurar repositório
    if not inicializar_git():
        return False
    
    if not adicionar_arquivos():
        return False
    
    if not fazer_commit():
        return False
    
    # Mostrar próximos passos
    mostrar_instrucoes()
    
    print("\n" + "=" * 60)
    print("    CONFIGURAÇÃO CONCLUÍDA!")
    print("=" * 60)
    print("\n🎉 Seu projeto está pronto para ser enviado ao GitHub!")
    print("📋 Siga as instruções acima para criar o repositório")
    
    return True

if __name__ == "__main__":
    try:
        sucesso = main()
        if not sucesso:
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\nConfiguração cancelada pelo usuário.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ ERRO inesperado: {e}")
        sys.exit(1)
