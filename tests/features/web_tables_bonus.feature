# language: pt
Funcionalidade: Web Tables - Desafio QA
Como um usuário do sistema
Quero realizar operações CRUD na Web Tables
Para validar as funcionalidades conforme especificado no desafio

Cenário: Criar, editar e deletar um registro (Requisito Principal)
Dado que estou no site https://demoqa.com/ para web tables
Quando eu escolho a opção Elements na página inicial
E clico no submenu Web Tables
E crio um novo registro
E edito o novo registro criado
E deleto o novo registro criado
Então todas as operações devem ser executadas com sucesso

@bonus
Cenário: Criar 12 registros dinamicamente (Bônus)
Dado que estou na página Web Tables
Quando eu crio 12 registros de forma dinâmica através do cucumber
Então todos os 12 registros devem ser processados com sucesso

@bonus
Cenário: Deletar todos os registros criados (Bônus)
Dado que estou na página Web Tables
E existem registros na tabela
Quando eu deleto todos os novos registros criados
Então todos os registros devem ser removidos