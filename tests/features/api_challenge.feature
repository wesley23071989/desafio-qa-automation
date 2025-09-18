# language: pt
@api
Funcionalidade: Fluxo de API da Book Store (DemoQA)
Como QA
Quero criar um usuário, obter token, autorizar, escolher 2 livros e validar no perfil
Para comprovar o funcionamento end-to-end pedido no desafio

Contexto:
Dado que estou conectado à API

Cenário: Criar usuário via API
Quando eu crio um novo usuário com dados válidos
Então o usuário deve ser criado com sucesso
E o status code deve ser 201
E o usuário deve ter um ID válido

Cenário: Testar autenticação de usuário
Dado que existe um usuário criado
Quando eu gero o token de acesso para esse usuário
Então o token deve ser gerado com sucesso
E o status code deve ser 200
E verifico que o usuário está autorizado

@e2e
Cenário: Fluxo completo com livros (E2E)
Dado que eu crio um novo usuário e gero um token válido
Quando eu verifico que o usuário está autorizado
E eu listo os livros disponíveis da Book Store
E eu seleciono 2 livros válidos pelo ISBN
E eu adiciono esses 2 livros ao usuário
Então os detalhes do usuário devem conter exatamente esses 2 livros
E cada livro retornado deve corresponder aos ISBNs selecionados
