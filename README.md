# 🎯 Desafio QA Automation - Accenture

## 📋 Descrição
Este repositório contém a implementação **COMPLETA** do desafio técnico de QA Automation da Accenture, seguindo **EXATAMENTE** todas as especificações do desafio, demonstrando versatilidade técnica e conhecimento em diferentes tecnologias.

## 🏗️ Estrutura do Projeto

```
DesafioQA/
├── behave.ini                    # Configuração Behave
├── config/                       # Configurações
│   └── settings.py               # Configurações gerais
├── requirements.txt              # Dependências Python
├── upload_file.txt               # Arquivo .txt para upload (conforme desafio)
├── tests/                        # Todos os testes BDD
│   └── features/                 # Cenários BDD (Gherkin)
│       ├── api_challenge.feature         # API BDD
│       ├── practice_form.feature         # Practice Form BDD
│       ├── browser_windows.feature       # Browser Windows BDD
│       ├── progress_bar.feature          # Progress Bar BDD
│       ├── sortable.feature              # Sortable BDD
│       ├── web_tables_bonus.feature      # Web Tables BDD (CRUD + Bônus)
│       ├── environment.py                # Hooks do Behave
│       └── steps/                        # Implementação dos steps BDD
│           ├── common_steps.py           # Steps comuns
│           ├── api_challenge_steps.py    # Steps API
│           ├── practice_form_steps.py    # Steps Practice Form
│           ├── browser_windows_steps.py  # Steps Browser Windows
│           ├── progress_bar_steps.py     # Steps Progress Bar
│           ├── sortable_steps.py         # Steps Sortable
│           └── web_tables_steps.py       # Steps Web Tables
├── utils/                        # Utilitários
│   ├── api_client.py             # Cliente para testes de API
│   └── driver_manager.py         # Gerenciamento do WebDriver
├── .gitignore                    # Arquivos ignorados pelo Git
└── README.md                     # Este arquivo
```

## 🎯 Desafio Implementado - SEGUINDO EXATAMENTE AS ESPECIFICAÇÕES

### **🔗 API (BDD)**
- ✅ **Criar usuário** via API
- ✅ **Gerar token** de acesso
- ✅ **Autorizar usuário**
- ✅ **Listar livros** disponíveis
- ✅ **Reservar 2 livros**
- ✅ **Listar detalhes** do usuário com livros

### **🖥️ Frontend (BDD) - Seguindo EXATAMENTE o desafio**

#### **📝 Practice Form**
- ✅ Acessar https://demoqa.com/
- ✅ Escolher opção **Forms** na página inicial
- ✅ Clicar no submenu **Practice Form**
- ✅ Preencher **todo o formulário** com valores aleatórios
- ✅ Upload de arquivo **.txt** (arquivo na pasta correta do projeto)
- ✅ **Submeter** o formulário
- ✅ **Popup aberto** após submit
- ✅ **Fechar o popup**

#### **🪟 Browser Windows**
- ✅ Acessar https://demoqa.com/
- ✅ Escolher opção **Alerts, Frame & Windows** na página inicial
- ✅ Clicar no submenu **Browser Windows**
- ✅ Clicar no botão **New Window**
- ✅ **Nova janela aberta**
- ✅ Validar mensagem **"This is a sample page"**
- ✅ **Fechar a nova janela**

#### **📊 Web Tables (Requisito Principal + Bônus)**
- ✅ Acessar https://demoqa.com/
- ✅ Escolher opção **Elements** na página inicial
- ✅ Clicar no submenu **Web Tables**
- ✅ **Criar** um novo registro
- ✅ **Editar** o novo registro criado
- ✅ **Deletar** o novo registro criado
- ✅ **BÔNUS**: Criar **12 registros dinamicamente** através do cucumber
- ✅ **BÔNUS**: Deletar **todos os registros** criados

#### **📈 Progress Bar**
- ✅ Acessar https://demoqa.com/
- ✅ Escolher opção **Widgets** na página inicial
- ✅ Clicar no submenu **Progress Bar**
- ✅ Clicar no botão **Start**
- ✅ **Parar antes dos 25%**
- ✅ **Validar** que o valor é ≤ 25%
- ✅ **Apertar Start novamente**
- ✅ **Chegar aos 100%**
- ✅ **Resetar** a progress bar

#### **🔄 Sortable**
- ✅ Acessar https://demoqa.com/
- ✅ Escolher opção **Interactions** na página inicial
- ✅ Clicar no submenu **Sortable**
- ✅ Utilizar métodos de **drag and drop**
- ✅ Colocar elementos na **ordem crescente**

## 🚀 Como Executar

### **1. Pré-requisitos**
```bash
# Instalar Python 3.8+
# Instalar Chrome/Chromium
```

### **2. Instalação**
```bash
pip install -r requirements.txt
```

### **3. Executar TODOS os Testes BDD (Recomendado)**
```bash
# Executa todos os cenários BDD em modo headless
behave tests/features/ --format pretty
```

### **4. Executar Testes Específicos**

#### **API BDD**
```bash
behave tests/features/api_challenge.feature --format pretty
```

#### **Frontend BDD Individual**
```bash
# Practice Form
behave tests/features/practice_form.feature --format pretty

# Browser Windows  
behave tests/features/browser_windows.feature --format pretty

# Web Tables (Requisito Principal + Bônus)
behave tests/features/web_tables_bonus.feature --format pretty

# Progress Bar
behave tests/features/progress_bar.feature --format pretty

# Sortable
behave tests/features/sortable.feature --format pretty
```

## 📊 Resultados dos Testes

### **🎉 ÚLTIMA EXECUÇÃO COMPLETA - 100% SUCESSO:**
```
✅ 6 features passed, 0 failed
✅ 10 scenarios passed, 0 failed  
✅ 62 steps passed, 0 failed
⏱️ Tempo: 8m23s
```

### **📈 Cobertura Detalhada:**
- **✅ API BDD**: 100% - Usuário, token, autorização, livros
- **✅ Practice Form**: 100% - Formulário completo, upload .txt, popup
- **✅ Browser Windows**: 100% - Nova janela, validação mensagem
- **✅ Web Tables CRUD**: 100% - Criar, editar, deletar
- **✅ Web Tables Bônus**: 100% - 12 registros dinâmicos + deleção em massa
- **✅ Progress Bar**: 100% - Start, parar <25%, 100%, reset
- **✅ Sortable**: 100% - Drag and drop ordem crescente

## 🔧 Configurações Técnicas

### **🎭 Modo Headless**
Os testes executam em **modo headless** por padrão para melhor performance e compatibilidade CI/CD.

### **📊 Dados Dinâmicos**
Utiliza a biblioteca **Faker** para gerar dados aleatórios em todos os testes, garantindo variabilidade.

### **🛡️ Estabilidade**
- **Tratamento robusto** de ads que interceptam cliques
- **Múltiplas tentativas** para elementos instáveis
- **JavaScript execution** para cliques mais confiáveis
- **Waits explícitos** para sincronização
- **Error handling** para cenários edge

### **📁 Arquivo Upload**
O arquivo `upload_file.txt` está na **pasta correta do projeto** conforme especificado no desafio.

## 🏆 Diferenciais

- ✅ **100% dos requisitos implementados** seguindo EXATAMENTE o desafio
- ✅ **BDD completo** com Behave/Gherkin em português
- ✅ **Estrutura limpa e organizada**
- ✅ **Tratamento robusto** de instabilidades da página
- ✅ **Execução headless** para eficiência
- ✅ **Dados dinâmicos** com Faker
- ✅ **Error handling** avançado
- ✅ **Page Object Model** (onde aplicável)
- ✅ **Documentação completa**

## 🎯 Conformidade com Desafio

Este projeto implementa **EXATAMENTE** todos os requisitos especificados no desafio:

1. **✅ Navegação correta** para cada seção
2. **✅ Sequência exata** de passos conforme especificado
3. **✅ Validações específicas** mencionadas no desafio
4. **✅ Upload de arquivo .txt** na pasta correta
5. **✅ Bônus completo** - 12 registros dinâmicos + deleção
6. **✅ BDD com Cucumber/Behave** conforme solicitado

---

## 📞 Contato

**Projeto desenvolvido para o Desafio Técnico QA Automation - Accenture**

*Demonstrando expertise em automação de testes, BDD, Selenium WebDriver, API Testing e boas práticas de QA.*