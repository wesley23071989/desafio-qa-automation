# Desafio QA Automation - Accenture

## Descrição
Este repositório contém a implementação completa do desafio técnico de QA Automation , seguindo o que foi solicitado no desafio.

```

## Desafio Implementado - Seguindo Exatamente as Especificações

### API (BDD)
- Criar usuário via API
- Gerar token de acesso
- Autorizar usuário
- Listar livros disponíveis
- Reservar 2 livros
- Listar detalhes do usuário com livros

### Frontend (BDD) - Seguindo Exatamente o Desafio

#### Practice Form
- Acessar https://demoqa.com/
- Escolher opção Forms na página inicial
- Clicar no submenu Practice Form
- Preencher todo o formulário com valores aleatórios
- Upload de arquivo .txt (arquivo na pasta correta do projeto)
- Submeter o formulário
- Popup aberto após submit
- Fechar o popup

#### Browser Windows
- Acessar https://demoqa.com/
- Escolher opção Alerts, Frame & Windows na página inicial
- Clicar no submenu Browser Windows
- Clicar no botão New Window
- Nova janela aberta
- Validar mensagem "This is a sample page"
- Fechar a nova janela

#### Web Tables (Requisito Principal + Bônus)
- Acessar https://demoqa.com/
- Escolher opção Elements na página inicial
- Clicar no submenu Web Tables
- Criar um novo registro
- Editar o novo registro criado
- Deletar o novo registro criado
- BÔNUS: Criar 12 registros dinamicamente através do cucumber
- BÔNUS: Deletar todos os registros criados

#### Progress Bar
- Acessar https://demoqa.com/
- Escolher opção Widgets na página inicial
- Clicar no submenu Progress Bar
- Clicar no botão Start
- Parar antes dos 25%
- Validar que o valor é menor ou igual a 25%
- Apertar Start novamente
- Chegar aos 100%
- Resetar a progress bar

#### Sortable
- Acessar https://demoqa.com/
- Escolher opção Interactions na página inicial
- Clicar no submenu Sortable
- Utilizar métodos de drag and drop
- Colocar elementos na ordem crescente

## Como Executar

### Pré-requisitos
```bash
# Instalar Python 3.8+
# Instalar Chrome/Chromium
```

### Instalação
```bash
pip install -r requirements.txt
```

### Executar Todos os Testes BDD (Recomendado)
```bash
# Executa todos os cenários BDD em modo headless
behave tests/features/ --format pretty
```

### Executar Testes Específicos

#### API BDD
```bash
behave tests/features/api_challenge.feature --format pretty
```

#### Frontend BDD Individual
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

## Resultados dos Testes

### Última Execução Completa - 100% Sucesso
```
6 features passed, 0 failed
10 scenarios passed, 0 failed  
62 steps passed, 0 failed
Tempo: 8m23s
```

## Configurações Técnicas

### Modo Headless
Os testes executam em modo headless por padrão para melhor performance e compatibilidade CI/CD.

### Dados Dinâmicos
Utiliza a biblioteca Faker para gerar dados aleatórios em todos os testes, garantindo variabilidade.

---

## Tecnologias Utilizadas

- **Python 3.8+**
- **Selenium WebDriver**
- **Behave (BDD Framework)**
- **Faker (Dados Dinâmicos)**
- **Requests (API Testing)**
- **Chrome/Chromium WebDriver**

## Contato

Projeto desenvolvido para o Desafio Técnico QA Automation - Accenture

Wesley silva
