#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script Final - Criar Repositorio GitHub
Prepara tudo para criar o repositorio 'calculator' no GitHub
"""

import os
import subprocess
import sys
import webbrowser

def verificar_arquivos():
    """Verifica se todos os arquivos estao presentes"""
    arquivos_necessarios = [
        'calculator_fixed.py',
        'calculator.py', 
        'calculator_test.py',
        'demo_calculator.py',
        'COMO_USAR.md',
        'README.md',
        'requirements.txt',
        'LICENSE',
        '.gitignore'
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
    """Configura o repositorio Git"""
    print("\nConfigurando Git...")
    
    try:
        # Verificar se ja e um repositorio Git
        if os.path.exists('.git'):
            print("OK - Repositorio Git ja inicializado")
        else:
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

def mostrar_instrucoes():
    """Mostra instrucoes para criar o repositorio no GitHub"""
    print("\n" + "=" * 60)
    print("    CRIAR REPOSITORIO 'calculator' NO GITHUB")
    print("=" * 60)
    
    print("\nPASSO 1: Criar Repositorio")
    print("1. Acesse: https://github.com/new")
    print("2. Nome do repositorio: calculator")
    print("3. Descricao: Calculadora Python com interface melhorada e operacoes matematicas avancadas")
    print("4. Marque: Public (repositorio publico)")
    print("5. NAO marque 'Add a README file'")
    print("6. NAO marque 'Add .gitignore'") 
    print("7. NAO marque 'Choose a license'")
    print("8. Clique em 'Create repository'")
    
    print("\nPASSO 2: Conectar ao Repositorio")
    print("Apos criar, execute os comandos que aparecerao:")
    print("git remote add origin https://github.com/SEU_USUARIO/calculator.git")
    print("git branch -M main")
    print("git push -u origin main")
    
    print("\nPASSO 3: Verificar Upload")
    print("Acesse: https://github.com/SEU_USUARIO/calculator")
    print("Verifique se todos os arquivos estao la")
    
    # Perguntar se quer abrir o GitHub
    try:
        resposta = input("\nAbrir GitHub automaticamente? (s/n): ").lower().strip()
        if resposta in ['s', 'sim', 'y', 'yes']:
            webbrowser.open('https://github.com/new')
            print("OK - GitHub aberto no navegador")
    except KeyboardInterrupt:
        print("\nOperacao cancelada")

def criar_comandos_upload():
    """Cria um arquivo com os comandos para upload"""
    comandos = """# Comandos para fazer upload da calculadora para o GitHub

# 1. Conectar ao repositorio remoto (substitua SEU_USUARIO pelo seu username)
git remote add origin https://github.com/SEU_USUARIO/calculator.git

# 2. Renomear branch para main
git branch -M main

# 3. Fazer upload dos arquivos
git push -u origin main

# 4. Verificar se funcionou
# Acesse: https://github.com/SEU_USUARIO/calculator
"""
    
    with open('comandos_upload.txt', 'w', encoding='utf-8') as f:
        f.write(comandos)
    
    print("OK - Arquivo 'comandos_upload.txt' criado com os comandos")

def main():
    """Funcao principal"""
    print("=" * 60)
    print("    CRIAR REPOSITORIO 'calculator' NO GITHUB")
    print("=" * 60)
    
    # Verificar arquivos
    if not verificar_arquivos():
        print("\nERRO: Configure os arquivos antes de continuar")
        return False
    
    # Configurar Git
    if not configurar_git():
        print("\nERRO: Erro na configuracao do Git")
        return False
    
    # Criar comandos de upload
    criar_comandos_upload()
    
    # Mostrar instrucoes
    mostrar_instrucoes()
    
    print("\n" + "=" * 60)
    print("    CONFIGURACAO CONCLUIDA!")
    print("=" * 60)
    print("\nSUCESSO: Seu projeto esta pronto para upload!")
    print("Siga as instrucoes acima para criar o repositorio 'calculator'")
    print("Use o arquivo 'comandos_upload.txt' para os comandos")
    
    return True

if __name__ == "__main__":
    try:
        sucesso = main()
        if not sucesso:
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\nUpload cancelado pelo usuario.")
        sys.exit(1)
    except Exception as e:
        print(f"\nERRO inesperado: {e}")
        sys.exit(1)
