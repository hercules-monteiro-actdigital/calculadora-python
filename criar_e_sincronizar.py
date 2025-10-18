#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script Final - Criar e Sincronizar Repositorio Calculator
Abre GitHub e tenta sincronizar automaticamente
"""

import os
import subprocess
import sys
import webbrowser
import time

def abrir_github():
    """Abre o GitHub para criacao do repositorio"""
    print("Abrindo GitHub para criacao do repositorio...")
    
    try:
        webbrowser.open('https://github.com/new')
        print("OK: GitHub aberto no navegador")
        return True
    except Exception as e:
        print(f"ERRO ao abrir navegador: {e}")
        return False

def mostrar_instrucoes():
    """Mostra instrucoes para criar o repositorio"""
    print("\n" + "=" * 60)
    print("    CRIAR REPOSITORIO 'calculator' NO GITHUB")
    print("=" * 60)
    
    print("\nINSTRUCOES:")
    print("1. Nome do repositorio: calculator")
    print("2. Descricao: Calculadora Python com interface melhorada e operacoes matematicas avancadas")
    print("3. Marque: Public (repositorio publico)")
    print("4. NAO marque 'Add a README file'")
    print("5. NAO marque 'Add .gitignore'")
    print("6. NAO marque 'Choose a license'")
    print("7. Clique em 'Create repository'")
    
    print("\nAPOS CRIAR:")
    print("1. Copie a URL do repositorio")
    print("2. Volte aqui e pressione ENTER")
    print("3. Cole a URL quando solicitado")

def obter_url():
    """Obtem a URL do repositorio"""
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

def configurar_e_fazer_push(url):
    """Configura o remote e faz push"""
    try:
        print(f"\nConfigurando remote: {url}")
        
        # Remover remote existente se houver
        subprocess.run(['git', 'remote', 'remove', 'origin'], capture_output=True)
        
        # Adicionar novo remote
        resultado = subprocess.run(['git', 'remote', 'add', 'origin', url], capture_output=True, text=True)
        
        if resultado.returncode != 0:
            print(f"ERRO ao configurar remote: {resultado.stderr}")
            return False
        
        print("OK: Remote configurado")
        
        # Renomear branch para main
        subprocess.run(['git', 'branch', '-M', 'main'], check=True)
        print("OK: Branch renomeada para main")
        
        # Fazer push
        print("Fazendo push para o GitHub...")
        resultado = subprocess.run(['git', 'push', '-u', 'origin', 'main'], capture_output=True, text=True)
        
        if resultado.returncode == 0:
            print("SUCESSO: Repositorio sincronizado!")
            print(f"Acesse: {url}")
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
    print("    CRIAR E SINCRONIZAR REPOSITORIO CALCULATOR")
    print("=" * 60)
    
    # Abrir GitHub
    if not abrir_github():
        return False
    
    # Mostrar instrucoes
    mostrar_instrucoes()
    
    # Aguardar criacao
    input("\nPressione ENTER quando o repositorio estiver criado...")
    
    # Obter URL
    url = obter_url()
    if not url:
        return False
    
    # Configurar e fazer push
    if not configurar_e_fazer_push(url):
        return False
    
    print("\n" + "=" * 60)
    print("    SINCRONIZACAO CONCLUIDA!")
    print("=" * 60)
    print("Repositorio 'calculator' criado e sincronizado com sucesso!")
    print(f"Acesse: {url}")
    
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
