#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Calculadora Melhorada - Versão Corrigida
Funciona tanto interativamente quanto em modo de teste
"""

import os
import sys

def limpar_tela():
    """Limpa a tela do terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')

def exibir_cabecalho():
    """Exibe o cabeçalho da calculadora"""
    print("=" * 50)
    print("    CALCULADORA MELHORADA")
    print("=" * 50)

def exibir_menu():
    """Exibe o menu de operações de forma compacta e clara"""
    print("\nOPERACOES DISPONIVEIS:")
    print("+-------------------------------------------+")
    print("| 1. Soma (+)        | 2. Subtracao (-)    |")
    print("| 3. Multiplicacao (*) | 4. Divisao (/)      |")
    print("| 5. Potenciacao (^) | 6. Raiz Quadrada     |")
    print("| 7. Porcentagem (%) | 8. Sair (0)          |")
    print("+-------------------------------------------+")

def obter_numero(mensagem):
    """Obtém um número válido do usuário"""
    while True:
        try:
            valor = float(input(f"{mensagem}: "))
            return valor
        except ValueError:
            print("ERRO: Digite um numero valido!")
            continue
        except EOFError:
            print("\nEntrada interrompida. Encerrando...")
            sys.exit(0)

def obter_operacao():
    """Obtém a operação desejada do usuário"""
    while True:
        try:
            opcao = input("\nEscolha uma operacao (1-8): ").strip()
            
            if opcao == '0':
                return 'sair'
            elif opcao in ['1', '2', '3', '4', '5', '6', '7', '8']:
                return opcao
            else:
                print("ERRO: Opcao invalida! Digite um numero de 1 a 8 (ou 0 para sair)")
        except KeyboardInterrupt:
            print("\n\nCalculadora encerrada pelo usuario.")
            sys.exit(0)
        except EOFError:
            print("\nEntrada interrompida. Encerrando...")
            sys.exit(0)

def realizar_operacao(opcao, num1, num2=None):
    """Realiza a operação matemática selecionada"""
    operacoes = {
        '1': ('Soma', '+', lambda x, y: x + y),
        '2': ('Subtracao', '-', lambda x, y: x - y),
        '3': ('Multiplicacao', '*', lambda x, y: x * y),
        '4': ('Divisao', '/', lambda x, y: x / y if y != 0 else "Erro: Divisao por zero!"),
        '5': ('Potenciacao', '^', lambda x, y: x ** y),
        '6': ('Raiz Quadrada', 'sqrt', lambda x, y: x ** 0.5),
        '7': ('Porcentagem', '%', lambda x, y: (x * y) / 100)
    }
    
    nome, simbolo, funcao = operacoes[opcao]
    
    if opcao == '6':  # Raiz quadrada
        resultado = funcao(num1, 0)
        print(f"\nRESULTADO: sqrt({num1}) = {resultado:.4f}")
    elif opcao == '7':  # Porcentagem
        resultado = funcao(num1, num2)
        print(f"\nRESULTADO: {num1}% de {num2} = {resultado:.4f}")
    else:
        resultado = funcao(num1, num2)
        if isinstance(resultado, str):
            print(f"\nERRO: {resultado}")
        else:
            print(f"\nRESULTADO: {num1} {simbolo} {num2} = {resultado:.4f}")
    
    return resultado

def modo_teste():
    """Executa a calculadora em modo de teste"""
    print("\n=== MODO TESTE ===")
    print("Executando operacoes de exemplo...\n")
    
    # Teste das operações
    testes = [
        ("1", "Soma", 10, 5),
        ("2", "Subtracao", 15, 7),
        ("3", "Multiplicacao", 4, 6),
        ("4", "Divisao", 20, 4),
        ("5", "Potenciacao", 2, 8),
        ("6", "Raiz Quadrada", 25, None),
        ("7", "Porcentagem", 15, 200)
    ]
    
    for opcao, nome, num1, num2 in testes:
        print(f"--- {nome} ---")
        realizar_operacao(opcao, num1, num2)
        print()
    
    print("=== TESTE CONCLUIDO ===")

def main():
    """Função principal da calculadora"""
    # Verificar se está sendo executado em modo de teste
    if len(sys.argv) > 1 and sys.argv[1] == "--teste":
        modo_teste()
        return
    
    while True:
        limpar_tela()
        exibir_cabecalho()
        exibir_menu()
        
        opcao = obter_operacao()
        
        if opcao == 'sair':
            print("\nObrigado por usar a Calculadora Melhorada!")
            break
        
        # Obter números baseado na operação
        if opcao == '6':  # Raiz quadrada - só precisa de um número
            num1 = obter_numero("Digite o numero para calcular a raiz quadrada")
            num2 = None
        else:
            num1 = obter_numero("Digite o primeiro numero")
            num2 = obter_numero("Digite o segundo numero")
        
        # Realizar operação
        resultado = realizar_operacao(opcao, num1, num2)
        
        # Perguntar se quer continuar
        print("\n" + "="*50)
        try:
            continuar = input("Deseja fazer outra operacao? (s/n): ").lower().strip()
            if continuar not in ['s', 'sim', 'y', 'yes']:
                print("\nObrigado por usar a Calculadora Melhorada!")
                break
        except (EOFError, KeyboardInterrupt):
            print("\nObrigado por usar a Calculadora Melhorada!")
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nCalculadora encerrada pelo usuario.")
        sys.exit(0)
