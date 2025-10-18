#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para Sincronizar Repositorio Calculator
Abre GitHub e prepara para upload automatico
"""

import os
import subprocess
import sys
import webbrowser
import time

def verificar_git_status():
    """Verifica o status do Git"""
    try:
        resultado = subprocess.run(['git', 'status', '--porcelain'], capture_output=True, text=True)
        if resultado.returncode == 0:
            if resultado.stdout.strip():
                print("Arquivos pendentes encontrados:")
                print(resultado.stdout)
                return False
            else:
                print("OK: Git limpo, pronto para push")
                return True
        else:
            print("ERRO: Nao foi possivel verificar status do Git")
            return False
    except Exception as e:
        print(f"ERRO: {e}")
        return False

def abrir_github_criacao():
    """Abre o GitHub para criacao do repositorio"""
    print("Abrindo GitHub para criacao do repositorio...")
    
    # URL para criar repositorio com parametros preenchidos
    url = "https://github.com/new"
    
    try:
        webbrowser.open(url)
        print("OK: GitHub aberto no navegador")
        print("\nINSTRUCOES:")
        print("1. Nome do repositorio: calculator")
        print("2. Descricao: Calculadora Python com interface melhorada e operacoes matematicas avancadas")
        print("3. Marque: Public")
        print("4. NAO marque 'Add a README file'")
        print("5. NAO marque 'Add .gitignore'")
        print("6. NAO marque 'Choose a license'")
        print("7. Clique em 'Create repository'")
        return True
    except Exception as e:
        print(f"ERRO ao abrir navegador: {e}")
        return False

def aguardar_criacao():
    """Aguarda o usuario criar o repositorio"""
    print("\n" + "=" * 60)
    print("    AGUARDANDO CRIACAO DO REPOSITORIO")
    print("=" * 60)
    
    print("Apos criar o repositorio 'calculator' no GitHub:")
    print("1. Copie a URL do repositorio")
    print("2. Volte aqui e pressione ENTER")
    print("3. Cole a URL quando solicitado")
    
    input("\nPressione ENTER quando o repositorio estiver criado...")

def obter_url_repositorio():
    """Obtem a URL do repositorio do usuario"""
    print("\nCole a URL do repositorio criado:")
    print("Exemplo: https://github.com/herculesmonteiro/calculator")
    
    url = input("URL: ").strip()
    
    if not url:
        print("ERRO: URL nao fornecida")
        return None
    
    if not url.startswith('https://github.com/'):
        print("ERRO: URL invalida")
        return None
    
    return url

def configurar_remote(url):
    """Configura o remote do Git"""
    try:
        # Remover remote existente se houver
        subprocess.run(['git', 'remote', 'remove', 'origin'], capture_output=True)
        
        # Adicionar novo remote
        resultado = subprocess.run(['git', 'remote', 'add', 'origin', url], capture_output=True, text=True)
        
        if resultado.returncode == 0:
            print("OK: Remote configurado")
            return True
        else:
            print(f"ERRO ao configurar remote: {resultado.stderr}")
            return False
            
    except Exception as e:
        print(f"ERRO: {e}")
        return False

def fazer_push():
    """Faz o push para o GitHub"""
    try:
        print("Fazendo push para o GitHub...")
        
        # Renomear branch para main
        subprocess.run(['git', 'branch', '-M', 'main'], check=True)
        print("OK: Branch renomeada para main")
        
        # Fazer push
        resultado = subprocess.run(['git', 'push', '-u', 'origin', 'main'], capture_output=True, text=True)
        
        if resultado.returncode == 0:
            print("SUCESSO: Repositorio sincronizado!")
            print("Acesse: https://github.com/herculesmonteiro/calculator")
            return True
        else:
            print(f"ERRO no push: {resultado.stderr}")
            return False
            
    except Exception as e:
        print(f"ERRO: {e}")
        return False

def main():
    """Funcao principal"""
    print("=" * 60)
    print("    SINCRONIZAR REPOSITORIO CALCULATOR")
    print("=" * 60)
    
    # Verificar status do Git
    if not verificar_git_status():
        print("\nERRO: Resolva os arquivos pendentes primeiro")
        return False
    
    # Abrir GitHub
    if not abrir_github_criacao():
        return False
    
    # Aguardar criacao
    aguardar_criacao()
    
    # Obter URL
    url = obter_url_repositorio()
    if not url:
        return False
    
    # Configurar remote
    if not configurar_remote(url):
        return False
    
    # Fazer push
    if not fazer_push():
        return False
    
    print("\n" + "=" * 60)
    print("    SINCRRONIZACAO CONCLUIDA!")
    print("=" * 60)
    print("Repositorio 'calculator' criado e sincronizado com sucesso!")
    
    return True

if __name__ == "__main__":
    try:
        sucesso = main()
        if not sucesso:
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\nSincronizacao cancelada pelo usuario.")
        sys.exit(1)
    except Exception as e:
        print(f"\nERRO inesperado: {e}")
        sys.exit(1)
