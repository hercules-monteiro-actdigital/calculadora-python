# 🚀 Como Criar o Repositório no GitHub

Este guia te ajudará a criar um repositório público no GitHub e fazer upload do projeto da calculadora.

## 📋 Pré-requisitos

- Conta no GitHub (crie em: https://github.com)
- Git instalado no seu computador
- Projeto da calculadora preparado

## 🔧 Passo a Passo

### 1. **Preparar o Projeto Local**

Primeiro, certifique-se de que todos os arquivos estão na pasta do projeto:

```
calculadora-melhorada/
├── calculator_fixed.py
├── calculator.py
├── calculator_test.py
├── demo_calculator.py
├── COMO_USAR.md
├── README.md
├── requirements.txt
├── LICENSE
├── .gitignore
└── install.py
```

### 2. **Inicializar o Git Local**

Abra o terminal na pasta do projeto e execute:

```bash
# Inicializar repositório Git
git init

# Adicionar todos os arquivos
git add .

# Fazer o primeiro commit
git commit -m "Initial commit: Calculadora Melhorada com interface otimizada"
```

### 3. **Criar Repositório no GitHub**

1. **Acesse o GitHub**: https://github.com
2. **Faça login** na sua conta
3. **Clique em "New"** (botão verde) ou vá para: https://github.com/new
4. **Preencha os dados**:
   - **Repository name**: `calculadora-melhorada`
   - **Description**: `Calculadora Python com interface melhorada e operações matemáticas avançadas`
   - **Visibilidade**: ✅ **Public** (repositório público)
   - **NÃO marque** "Add a README file" (já temos um)
   - **NÃO marque** "Add .gitignore" (já temos um)
   - **NÃO marque** "Choose a license" (já temos um)
5. **Clique em "Create repository"**

### 4. **Conectar Repositório Local ao GitHub**

Após criar o repositório, o GitHub mostrará instruções. Execute:

```bash
# Adicionar o repositório remoto (substitua SEU_USUARIO pelo seu username)
git remote add origin https://github.com/SEU_USUARIO/calculadora-melhorada.git

# Renomear branch principal para main (se necessário)
git branch -M main

# Fazer upload dos arquivos
git push -u origin main
```

### 5. **Verificar o Upload**

1. Acesse: https://github.com/SEU_USUARIO/calculadora-melhorada
2. Verifique se todos os arquivos estão lá
3. O README.md deve aparecer na página principal

## 🎯 Comandos Rápidos (Resumo)

```bash
# Na pasta do projeto
git init
git add .
git commit -m "Initial commit: Calculadora Melhorada"
git remote add origin https://github.com/SEU_USUARIO/calculadora-melhorada.git
git branch -M main
git push -u origin main
```

## 🔄 Atualizações Futuras

Para fazer alterações no futuro:

```bash
# Fazer alterações nos arquivos
git add .
git commit -m "Descrição das mudanças"
git push origin main
```

## 🛠️ Solução de Problemas

### Erro: "Repository not found"
- Verifique se o nome do usuário está correto
- Confirme se o repositório foi criado como público

### Erro: "Authentication failed"
- Configure suas credenciais do Git:
```bash
git config --global user.name "Seu Nome"
git config --global user.email "seu@email.com"
```

### Erro: "Permission denied"
- Use token de acesso pessoal em vez de senha
- Configure: https://github.com/settings/tokens

## 📱 Links Úteis

- **GitHub**: https://github.com
- **Documentação Git**: https://git-scm.com/doc
- **GitHub Desktop** (interface gráfica): https://desktop.github.com

## 🎉 Pronto!

Após seguir estes passos, seu repositório estará público no GitHub e qualquer pessoa poderá:

- Ver o código
- Fazer download
- Contribuir com melhorias
- Usar a calculadora

**Link do repositório**: `https://github.com/SEU_USUARIO/calculadora-melhorada`
