#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para Criar Repositorio Automaticamente
Tenta usar diferentes metodos para criar o repositorio no GitHub
"""

import os
import subprocess
import sys
import webbrowser
import time

def verificar_git_configurado():
    """Verifica se o Git esta configurado"""
    try:
        # Verificar se e um repositorio Git
        if not os.path.exists('.git'):
            print("ERRO: Repositorio Git nao inicializado")
            return False
        
        # Verificar se tem commits
        resultado = subprocess.run(['git', 'log', '--oneline'], capture_output=True, text=True)
        if resultado.returncode != 0 or not resultado.stdout.strip():
            print("ERRO: Nenhum commit encontrado")
            return False
        
        print("OK: Git configurado e com commits")
        return True
        
    except Exception as e:
        print(f"ERRO: {e}")
        return False

def tentar_criar_via_github_cli():
    """Tenta criar repositorio usando GitHub CLI"""
    try:
        print("Tentando usar GitHub CLI...")
        
        # Verificar se GitHub CLI esta instalado
        resultado = subprocess.run(['gh', '--version'], capture_output=True, text=True)
        if resultado.returncode != 0:
            print("GitHub CLI nao encontrado")
            return False
        
        print("GitHub CLI encontrado")
        
        # Tentar criar repositorio
        comando = [
            'gh', 'repo', 'create', 'calculator',
            '--public',
            '--description', 'Calculadora Python com interface melhorada e operacoes matematicas avancadas',
            '--source', '.',
            '--remote', 'origin',
            '--push'
        ]
        
        print("Executando comando GitHub CLI...")
        resultado = subprocess.run(comando, capture_output=True, text=True)
        
        if resultado.returncode == 0:
            print("SUCESSO: Repositorio criado via GitHub CLI!")
            print(f"URL: {resultado.stdout.strip()}")
            return True
        else:
            print(f"ERRO GitHub CLI: {resultado.stderr}")
            return False
            
    except Exception as e:
        print(f"ERRO: {e}")
        return False

def abrir_github_automaticamente():
    """Abre o GitHub automaticamente para criacao manual"""
    print("Abrindo GitHub para criacao manual...")
    
    # URL para criar repositorio
    url = "https://github.com/new"
    
    # Parametros preenchidos
    params = {
        'name': 'calculator',
        'description': 'Calculadora Python com interface melhorada e operacoes matematicas avancadas',
        'visibility': 'public'
    }
    
    # Construir URL com parametros
    url_completa = f"{url}?name={params['name']}&description={params['description']}&visibility={params['visibility']}"
    
    try:
        webbrowser.open(url_completa)
        print("OK: GitHub aberto no navegador")
        print("Preencha os dados e clique em 'Create repository'")
        return True
    except Exception as e:
        print(f"ERRO ao abrir navegador: {e}")
        return False

def mostrar_comandos_upload():
    """Mostra os comandos para fazer upload apos criar o repositorio"""
    print("\n" + "=" * 60)
    print("    COMANDOS PARA UPLOAD APOS CRIAR REPOSITORIO")
    print("=" * 60)
    
    comandos = """
# Apos criar o repositorio 'calculator' no GitHub, execute:

# 1. Conectar ao repositorio remoto
git remote add origin https://github.com/SEU_USUARIO/calculator.git

# 2. Renomear branch para main
git branch -M main

# 3. Fazer upload dos arquivos
git push -u origin main

# 4. Verificar se funcionou
# Acesse: https://github.com/SEU_USUARIO/calculator
"""
    
    print(comandos)
    
    # Salvar comandos em arquivo
    with open('comandos_upload_final.txt', 'w', encoding='utf-8') as f:
        f.write(comandos)
    
    print("Comandos salvos em 'comandos_upload_final.txt'")

def main():
    """Funcao principal"""
    print("=" * 60)
    print("    CRIAR REPOSITORIO AUTOMATICO - CALCULADORA")
    print("=" * 60)
    
    # Verificar se Git esta configurado
    if not verificar_git_configurado():
        print("\nERRO: Configure o Git primeiro")
        print("Execute: python criar_repositorio.py")
        return False
    
    print("\nTentando metodos automaticos...")
    
    # Tentar GitHub CLI primeiro
    if tentar_criar_via_github_cli():
        print("\nSUCESSO: Repositorio criado automaticamente!")
        return True
    
    print("\nGitHub CLI nao funcionou, tentando metodo manual...")
    
    # Abrir GitHub automaticamente
    if abrir_github_automaticamente():
        print("\nGitHub aberto para criacao manual")
        print("Siga os passos na tela do navegador")
        
        # Mostrar comandos para upload
        mostrar_comandos_upload()
        
        print("\n" + "=" * 60)
        print("    PROXIMOS PASSOS")
        print("=" * 60)
        print("1. Preencha os dados no GitHub (ja preenchidos)")
        print("2. Clique em 'Create repository'")
        print("3. Execute os comandos em 'comandos_upload_final.txt'")
        print("4. Verifique: https://github.com/SEU_USUARIO/calculator")
        
        return True
    
    print("\nERRO: Nao foi possivel criar o repositorio automaticamente")
    print("Use o metodo manual: python criar_repositorio.py")
    return False

if __name__ == "__main__":
    try:
        sucesso = main()
        if not sucesso:
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\nOperacao cancelada pelo usuario.")
        sys.exit(1)
    except Exception as e:
        print(f"\nERRO inesperado: {e}")
        sys.exit(1)
