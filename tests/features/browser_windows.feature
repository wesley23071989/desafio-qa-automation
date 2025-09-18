# language: pt
Funcionalidade: Browser Windows - Desafio QA
Como um usuário do sistema
Eu quero testar a funcionalidade de Browser Windows conforme especificado no desafio
Para verificar o comportamento de múltiplas janelas

Cenário: Abrir nova janela e validar mensagem (Requisito do Desafio)
Dado que estou no site https://demoqa.com/
Quando eu escolho a opção Alerts, Frame & Windows na página inicial
E clico no submenu Browser Windows
E clico no botão New Window
Então uma nova janela deve ser aberta
E devo validar a mensagem "This is a sample page"
E devo fechar a nova janela aberta