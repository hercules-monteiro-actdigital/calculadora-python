#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para Resolver Problema do Token GitHub
Diagnostica e resolve problemas de autenticacao
"""

import os
import subprocess
import sys
import webbrowser
import json

def diagnosticar_token():
    """Diagnostica o problema do token"""
    print("=" * 60)
    print("    DIAGNOSTICO DO TOKEN GITHUB")
    print("=" * 60)
    
    print("\nPROBLEMA IDENTIFICADO:")
    print("O token tem permissao para LEITURA mas nao para CRIACAO de repositorios")
    print("Isso e comum com tokens limitados ou tokens de aplicacao")
    
    print("\nSOLUCOES POSSIVEIS:")
    print("1. Criar repositorio manualmente no GitHub")
    print("2. Usar GitHub CLI (se instalado)")
    print("3. Configurar novo token com permissoes completas")
    
    return True

def verificar_github_cli():
    """Verifica se GitHub CLI esta instalado"""
    try:
        resultado = subprocess.run(['gh', '--version'], capture_output=True, text=True)
        if resultado.returncode == 0:
            print(f"OK: GitHub CLI encontrado - {resultado.stdout.strip()}")
            return True
        else:
            print("GitHub CLI nao encontrado")
            return False
    except FileNotFoundError:
        print("GitHub CLI nao instalado")
        return False
    except Exception as e:
        print(f"ERRO: {e}")
        return False

def tentar_criar_com_github_cli():
    """Tenta criar repositorio usando GitHub CLI"""
    try:
        print("\nTentando criar repositorio com GitHub CLI...")
        
        # Verificar autenticacao
        resultado = subprocess.run(['gh', 'auth', 'status'], capture_output=True, text=True)
        if resultado.returncode != 0:
            print("ERRO: GitHub CLI nao autenticado")
            print("Execute: gh auth login")
            return False
        
        print("OK: GitHub CLI autenticado")
        
        # Criar repositorio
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

def criar_repositorio_manual():
    """Cria repositorio manualmente"""
    print("\n" + "=" * 60)
    print("    CRIAR REPOSITORIO MANUALMENTE")
    print("=" * 60)
    
    print("\nMETODO MANUAL (RECOMENDADO):")
    print("1. Acesse: https://github.com/new")
    print("2. Nome: calculator")
    print("3. Descricao: Calculadora Python com interface melhorada e operacoes matematicas avancadas")
    print("4. Public")
    print("5. NAO marque 'Add a README file'")
    print("6. NAO marque 'Add .gitignore'")
    print("7. NAO marque 'Choose a license'")
    print("8. Clique em 'Create repository'")
    
    # Abrir GitHub
    try:
        webbrowser.open('https://github.com/new')
        print("\nOK: GitHub aberto no navegador")
    except Exception as e:
        print(f"ERRO ao abrir navegador: {e}")
    
    return True

def configurar_token_novo():
    """Instrucoes para configurar novo token"""
    print("\n" + "=" * 60)
    print("    CONFIGURAR NOVO TOKEN (OPCIONAL)")
    print("=" * 60)
    
    print("\nPara resolver definitivamente o problema do token:")
    print("1. Acesse: https://github.com/settings/tokens")
    print("2. Clique em 'Generate new token'")
    print("3. Selecione 'Fine-grained personal access token'")
    print("4. Configure as permissoes:")
    print("   - Repository access: All repositories")
    print("   - Permissions: Contents (Read and write)")
    print("   - Permissions: Metadata (Read)")
    print("   - Permissions: Pull requests (Read and write)")
    print("5. Gere o token e configure no Cursor")
    
    return True

def fazer_upload_apos_criacao():
    """Prepara upload apos criacao manual"""
    print("\n" + "=" * 60)
    print("    UPLOAD APOS CRIACAO MANUAL")
    print("=" * 60)
    
    print("\nApos criar o repositorio 'calculator' manualmente:")
    print("1. Execute os comandos abaixo:")
    print("   git remote add origin https://github.com/herculesmonteiro/calculator.git")
    print("   git branch -M main")
    print("   git push -u origin main")
    
    print("\n2. Ou execute o script de upload:")
    print("   python fazer_upload_automatico.py")
    
    return True

def main():
    """Funcao principal"""
    print("=" * 60)
    print("    RESOLVER PROBLEMA DO TOKEN GITHUB")
    print("=" * 60)
    
    # Diagnosticar problema
    diagnosticar_token()
    
    # Verificar GitHub CLI
    if verificar_github_cli():
        print("\nTentando usar GitHub CLI...")
        if tentar_criar_com_github_cli():
            print("\nSUCESSO: Repositorio criado automaticamente!")
            return True
    
    # Metodo manual
    print("\nUsando metodo manual...")
    criar_repositorio_manual()
    
    # Instrucoes para novo token
    configurar_token_novo()
    
    # Preparar upload
    fazer_upload_apos_criacao()
    
    print("\n" + "=" * 60)
    print("    DIAGNOSTICO CONCLUIDO")
    print("=" * 60)
    print("Use o metodo manual para criar o repositorio")
    print("O token atual tem permissoes limitadas")
    
    return True

if __name__ == "__main__":
    try:
        sucesso = main()
        if not sucesso:
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\nDiagnostico cancelado pelo usuario.")
        sys.exit(1)
    except Exception as e:
        print(f"\nERRO inesperado: {e}")
        sys.exit(1)
