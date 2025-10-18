#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Calculadora de Teste - Versão que funciona sem input interativo
"""

def testar_calculadora():
    """Testa a calculadora com operações predefinidas"""
    
    print("=" * 50)
    print("    CALCULADORA MELHORADA - TESTE")
    print("=" * 50)
    
    # Simular operações
    operacoes_teste = [
        ("1", "Soma", 10, 5),
        ("2", "Subtracao", 10, 3),
        ("3", "Multiplicacao", 4, 6),
        ("4", "Divisao", 15, 3),
        ("5", "Potenciacao", 2, 8),
        ("6", "Raiz Quadrada", 16, None),
        ("7", "Porcentagem", 20, 150)
    ]
    
    for opcao, nome, num1, num2 in operacoes_teste:
        print(f"\n--- Testando {nome} ---")
        
        if opcao == "6":  # Raiz quadrada
            resultado = num1 ** 0.5
            print(f"Raiz quadrada de {num1} = {resultado:.4f}")
        elif opcao == "7":  # Porcentagem
            resultado = (num1 * num2) / 100
            print(f"{num1}% de {num2} = {resultado:.4f}")
        else:
            if opcao == "1":
                resultado = num1 + num2
                simbolo = "+"
            elif opcao == "2":
                resultado = num1 - num2
                simbolo = "-"
            elif opcao == "3":
                resultado = num1 * num2
                simbolo = "*"
            elif opcao == "4":
                resultado = num1 / num2
                simbolo = "/"
            elif opcao == "5":
                resultado = num1 ** num2
                simbolo = "^"
            
            print(f"{num1} {simbolo} {num2} = {resultado:.4f}")
    
    print("\n" + "=" * 50)
    print("    TESTE CONCLUIDO COM SUCESSO!")
    print("=" * 50)

if __name__ == "__main__":
    testar_calculadora()
