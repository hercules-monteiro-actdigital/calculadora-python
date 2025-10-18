#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de Upload Automatico
Faz upload da calculadora para o GitHub apos criacao manual
"""

import os
import subprocess
import sys
import time

def verificar_git_status():
    """Verifica se o Git esta pronto"""
    try:
        resultado = subprocess.run(['git', 'status', '--porcelain'], capture_output=True, text=True)
        if resultado.returncode == 0:
            if resultado.stdout.strip():
                print("AVISO: Arquivos pendentes encontrados")
                print("Fazendo commit automatico...")
                subprocess.run(['git', 'add', '.'], check=True)
                subprocess.run(['git', 'commit', '-m', 'Preparar upload para GitHub'], check=True)
                print("OK: Commit realizado")
            else:
                print("OK: Git limpo, pronto para push")
        return True
    except Exception as e:
        print(f"ERRO: {e}")
        return False

def configurar_remote():
    """Configura o remote do Git"""
    try:
        print("Configurando remote...")
        
        # Remover remote existente se houver
        subprocess.run(['git', 'remote', 'remove', 'origin'], capture_output=True)
        
        # Adicionar novo remote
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

def verificar_repositorio_existe():
    """Verifica se o repositorio existe no GitHub"""
    try:
        print("Verificando se o repositorio existe...")
        resultado = subprocess.run([
            'git', 'ls-remote', 'https://github.com/herculesmonteiro/calculator.git'
        ], capture_output=True, text=True)
        
        if resultado.returncode == 0:
            print("OK: Repositorio existe no GitHub")
            return True
        else:
            print("AVISO: Repositorio nao existe ainda")
            print("Crie o repositorio 'calculator' no GitHub primeiro")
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
            print("4. Execute este script novamente")
            return False
            
    except Exception as e:
        print(f"ERRO: {e}")
        return False

def aguardar_criacao():
    """Aguarda o usuario criar o repositorio"""
    print("\n" + "=" * 60)
    print("    AGUARDANDO CRIACAO DO REPOSITORIO")
    print("=" * 60)
    
    print("Crie o repositorio 'calculator' no GitHub:")
    print("1. Acesse: https://github.com/new")
    print("2. Nome: calculator")
    print("3. Descricao: Calculadora Python com interface melhorada")
    print("4. Public")
    print("5. Clique em 'Create repository'")
    
    print("\nApos criar, pressione ENTER para continuar...")
    input()

def main():
    """Funcao principal"""
    print("=" * 60)
    print("    UPLOAD AUTOMATICO - CALCULADORA")
    print("=" * 60)
    
    # Verificar Git
    if not verificar_git_status():
        return False
    
    # Verificar se repositorio existe
    if not verificar_repositorio_existe():
        aguardar_criacao()
        
        # Verificar novamente
        if not verificar_repositorio_existe():
            print("ERRO: Repositorio ainda nao existe")
            return False
    
    # Configurar remote
    if not configurar_remote():
        return False
    
    # Fazer push
    if not fazer_push():
        return False
    
    print("\n" + "=" * 60)
    print("    UPLOAD CONCLUIDO COM SUCESSO!")
    print("=" * 60)
    print("Repositorio 'calculator' sincronizado!")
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
