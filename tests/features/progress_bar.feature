# language: pt
Funcionalidade: Progress Bar - Desafio QA
Como um usuário do sistema
Eu quero testar a funcionalidade da Progress Bar conforme especificado no desafio
Para verificar o controle de progresso

Cenário: Controlar Progress Bar completo (Requisito do Desafio)
Dado que estou no site https://demoqa.com/
Quando eu escolho a opção Widgets na página inicial
E clico no submenu Progress Bar
E clico no botão Start
E paro antes dos 25%
Então devo validar que o valor da progress bar é menor ou igual aos 25%
Quando eu aperto Start novamente
E aguardo chegar aos 100%
Então devo resetar a progress bar