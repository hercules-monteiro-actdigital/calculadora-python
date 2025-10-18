# 🧮 Calculadora Melhorada - Como Usar

## 📋 Problema Resolvido
- **Antes**: Menu longo que exigia scroll no terminal
- **Depois**: Menu compacto em duas colunas, todas as opções visíveis

## 🚀 Como Executar

### 1. **Modo Interativo (Uso Normal)**
```bash
python calculator_fixed.py
```
- Execute o comando acima
- Escolha uma operação (1-8)
- Digite os números solicitados
- Veja o resultado
- Escolha se quer continuar (s/n)

### 2. **Modo Teste (Demonstração)**
```bash
python calculator_fixed.py --teste
```
- Executa automaticamente várias operações de exemplo
- Mostra como a calculadora funciona
- Não precisa de input do usuário

## ✨ Melhorias Implementadas

### 🎯 **Interface Melhorada**
```
+-------------------------------------------+
| 1. Soma (+)        | 2. Subtracao (-)    |
| 3. Multiplicacao (*) | 4. Divisao (/)      |
| 5. Potenciacao (^) | 6. Raiz Quadrada     |
| 7. Porcentagem (%) | 8. Sair (0)          |
+-------------------------------------------+
```

### 🔧 **Funcionalidades**
- ✅ Menu compacto em duas colunas
- ✅ Todas as opções visíveis sem scroll
- ✅ Validação robusta de entrada
- ✅ Mensagens de erro claras
- ✅ Suporte a operações avançadas
- ✅ Tratamento de erros (divisão por zero, etc.)

### 📊 **Operações Disponíveis**
1. **Soma** - Adição de dois números
2. **Subtração** - Subtração de dois números  
3. **Multiplicação** - Multiplicação de dois números
4. **Divisão** - Divisão de dois números
5. **Potenciação** - Um número elevado a outro
6. **Raiz Quadrada** - Raiz quadrada de um número
7. **Porcentagem** - Cálculo de porcentagem
8. **Sair** - Encerrar a calculadora

## 🛠️ Solução de Problemas

### Se não conseguir executar:
1. **Verifique se o Python está instalado:**
   ```bash
   python --version
   ```

2. **Execute o modo teste primeiro:**
   ```bash
   python calculator_fixed.py --teste
   ```

3. **Se houver erro de encoding:**
   - Use o arquivo `calculator_fixed.py` (já corrigido)
   - Evite caracteres especiais no terminal

## 📁 Arquivos Disponíveis
- `calculator_fixed.py` - Calculadora principal (RECOMENDADO)
- `calculator_test.py` - Versão de teste
- `demo_calculator.py` - Demonstração das melhorias

## 🎉 Resultado
A calculadora agora oferece uma experiência muito melhor:
- **Sem necessidade de scroll**
- **Interface clara e organizada**
- **Todas as opções visíveis simultaneamente**
- **Melhor usabilidade geral**
