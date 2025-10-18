#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para Fazer Upload da Calculadora
Tenta fazer push direto para o GitHub
"""

import os
import subprocess
import sys

def configurar_remote():
    """Configura o remote do Git"""
    try:
        # Adicionar remote
        resultado = subprocess.run([
            'git', 'remote', 'add', 'origin', 
            'https://github.com/herculesmonteiro/calculator.git'
        ], capture_output=True, text=True)
        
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
            print("\nSOLUCAO:")
            print("1. Crie o repositorio 'calculator' no GitHub primeiro")
            print("2. Acesse: https://github.com/new")
            print("3. Nome: calculator")
            print("4. Descricao: Calculadora Python com interface melhorada")
            print("5. Public")
            print("6. Execute este script novamente")
            return False
            
    except Exception as e:
        print(f"ERRO: {e}")
        return False

def verificar_repositorio():
    """Verifica se o repositorio existe"""
    try:
        resultado = subprocess.run([
            'git', 'ls-remote', 'https://github.com/herculesmonteiro/calculator.git'
        ], capture_output=True, text=True)
        
        if resultado.returncode == 0:
            print("OK: Repositorio existe no GitHub")
            return True
        else:
            print("AVISO: Repositorio nao existe ainda")
            return False
            
    except Exception as e:
        print(f"ERRO: {e}")
        return False

def main():
    """Funcao principal"""
    print("=" * 60)
    print("    FAZER UPLOAD DA CALCULADORA")
    print("=" * 60)
    
    # Verificar se repositorio existe
    if not verificar_repositorio():
        print("\nREPOSITORIO NAO EXISTE - CRIE PRIMEIRO:")
        print("1. Acesse: https://github.com/new")
        print("2. Nome: calculator")
        print("3. Descricao: Calculadora Python com interface melhorada")
        print("4. Public")
        print("5. Execute este script novamente")
        return False
    
    # Configurar remote
    if not configurar_remote():
        return False
    
    # Fazer push
    if not fazer_push():
        return False
    
    print("\n" + "=" * 60)
    print("    UPLOAD CONCLUIDO!")
    print("=" * 60)
    print("Repositorio 'calculator' sincronizado com sucesso!")
    print("Acesse: https://github.com/herculesmonteiro/calculator")
    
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
