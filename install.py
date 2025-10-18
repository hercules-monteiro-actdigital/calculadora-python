#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de Instalação - Calculadora Melhorada
Verifica dependências e configura o ambiente
"""

import sys
import os
import subprocess
import platform

def verificar_python():
    """Verifica se a versão do Python é compatível"""
    versao = sys.version_info
    if versao.major < 3 or (versao.major == 3 and versao.minor < 6):
        print("❌ ERRO: Python 3.6+ é necessário!")
        print(f"   Versão atual: {versao.major}.{versao.minor}.{versao.micro}")
        return False
    
    print(f"✅ Python {versao.major}.{versao.minor}.{versao.micro} - OK")
    return True

def verificar_arquivos():
    """Verifica se todos os arquivos necessários estão presentes"""
    arquivos_necessarios = [
        'calculator_fixed.py',
        'calculator_test.py',
        'demo_calculator.py',
        'README.md',
        'COMO_USAR.md'
    ]
    
    arquivos_faltando = []
    for arquivo in arquivos_necessarios:
        if not os.path.exists(arquivo):
            arquivos_faltando.append(arquivo)
    
    if arquivos_faltando:
        print("❌ ERRO: Arquivos faltando:")
        for arquivo in arquivos_faltando:
            print(f"   - {arquivo}")
        return False
    
    print("✅ Todos os arquivos necessários estão presentes")
    return True

def testar_calculadora():
    """Testa se a calculadora funciona corretamente"""
    try:
        print("🧪 Testando a calculadora...")
        resultado = subprocess.run([
            sys.executable, 'calculator_fixed.py', '--teste'
        ], capture_output=True, text=True, timeout=30)
        
        if resultado.returncode == 0:
            print("✅ Calculadora funcionando corretamente")
            return True
        else:
            print("❌ ERRO: Calculadora não funcionou corretamente")
            print(f"   Erro: {resultado.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print("❌ ERRO: Timeout ao testar a calculadora")
        return False
    except Exception as e:
        print(f"❌ ERRO: {e}")
        return False

def criar_atalho():
    """Cria um atalho para executar a calculadora"""
    sistema = platform.system().lower()
    
    if sistema == "windows":
        script_content = """@echo off
python calculator_fixed.py
pause"""
        with open('executar_calculadora.bat', 'w', encoding='utf-8') as f:
            f.write(script_content)
        print("✅ Atalho criado: executar_calculadora.bat")
        
    elif sistema in ["linux", "darwin"]:
        script_content = """#!/bin/bash
python3 calculator_fixed.py"""
        with open('executar_calculadora.sh', 'w', encoding='utf-8') as f:
            f.write(script_content)
        os.chmod('executar_calculadora.sh', 0o755)
        print("✅ Atalho criado: executar_calculadora.sh")
    
    else:
        print("⚠️  Sistema operacional não reconhecido, atalho não criado")

def main():
    """Função principal de instalação"""
    print("=" * 60)
    print("    INSTALAÇÃO - CALCULADORA MELHORADA")
    print("=" * 60)
    
    # Verificações
    if not verificar_python():
        return False
    
    if not verificar_arquivos():
        return False
    
    if not testar_calculadora():
        return False
    
    # Criar atalho
    criar_atalho()
    
    print("\n" + "=" * 60)
    print("    INSTALAÇÃO CONCLUÍDA COM SUCESSO!")
    print("=" * 60)
    print("\n📋 Como usar:")
    print("1. Modo interativo: python calculator_fixed.py")
    print("2. Modo teste: python calculator_fixed.py --teste")
    print("3. Demonstração: python demo_calculadora.py")
    print("\n🎉 A calculadora está pronta para uso!")
    
    return True

if __name__ == "__main__":
    try:
        sucesso = main()
        if not sucesso:
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\nInstalação cancelada pelo usuário.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ ERRO inesperado: {e}")
        sys.exit(1)
