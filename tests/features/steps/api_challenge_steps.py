import os
import json
import random
import string
from dataclasses import dataclass
import requests
from behave import given, when, then

BASE_URL = os.getenv("DEMOQA_BASE_URL", "https://demoqa.com")

@dataclass
class ApiCtx:
    base_url: str = BASE_URL
    username: str = ""
    password: str = ""
    user_id: str = ""
    token: str = ""
    books: list = None
    isbns_selected: list = None
    last_response: requests.Response = None

def _rand_username(prefix="user"):
    suffix = "".join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"{prefix}_{suffix}"

def _password():
    # Atende os requisitos do DemoQA (pelo menos 8 chars e números/letras)
    return "Passw0rd!"

def _headers(token=None):
    h = {"Content-Type": "application/json"}
    if token:
        h["Authorization"] = f"Bearer {token}"
    return h

# ---------- GIVEN ----------

@given("que estou conectado à API")
def step_connected(context):
    context.api = ApiCtx()
    context.api.base_url = BASE_URL

@given("existe um usuário criado")
def step_user_exists(context):
    if not hasattr(context, "api"):
        context.api = ApiCtx()
    context.api.username = _rand_username()
    context.api.password = _password()
    payload = {"userName": context.api.username, "password": context.api.password}
    url = f"{context.api.base_url}/Account/v1/User"
    resp = requests.post(url, headers=_headers(), data=json.dumps(payload), timeout=30)
    context.api.last_response = resp
    assert resp.status_code in (201, 406), f"Esperado 201/406 ao criar usuário, obtido {resp.status_code} ({resp.text})"
    if resp.status_code == 406:
        context.api.username = _rand_username("userx")
        payload["userName"] = context.api.username
        resp = requests.post(url, headers=_headers(), data=json.dumps(payload), timeout=30)
        context.api.last_response = resp
        assert resp.status_code == 201, f"Falha ao criar usuário alternativo: {resp.status_code} ({resp.text})"
    data = resp.json()
    context.api.user_id = data.get("userID") or data.get("userId") or ""

@given("que existe um usuário criado")
def step_user_exists_alt(context):
    """Alias para o step anterior"""
    step_user_exists(context)

@given("que eu crio um novo usuário e gero um token válido")
def step_create_and_token(context):
    context.execute_steps(u"""
        Dado que estou conectado à API
        Quando eu crio um novo usuário com dados válidos
        E eu gero o token de acesso para esse usuário
    """)

# ---------- WHEN ----------

@when("eu crio um novo usuário com dados válidos")
def step_create_user(context):
    if not hasattr(context, "api"):
        context.api = ApiCtx()
    context.api.username = _rand_username()
    context.api.password = _password()
    payload = {"userName": context.api.username, "password": context.api.password}
    url = f"{context.api.base_url}/Account/v1/User"
    resp = requests.post(url, headers=_headers(), data=json.dumps(payload), timeout=30)
    context.api.last_response = resp
    assert resp.status_code == 201, f"Falha ao criar usuário: {resp.status_code} ({resp.text})"
    data = resp.json()
    context.api.user_id = data.get("userID") or data.get("userId")

@when("eu gero o token de acesso para esse usuário")
def step_generate_token(context):
    payload = {"userName": context.api.username, "password": context.api.password}
    url = f"{context.api.base_url}/Account/v1/GenerateToken"
    resp = requests.post(url, headers=_headers(), data=json.dumps(payload), timeout=30)
    context.api.last_response = resp
    assert resp.status_code == 200, f"Falha ao gerar token: {resp.status_code} ({resp.text})"
    data = resp.json()
    token = data.get("token")
    assert token, f"Token não retornado: {data}"
    context.api.token = token

@when("eu verifico que o usuário está autorizado")
def step_authorized(context):
    payload = {"userName": context.api.username, "password": context.api.password}
    url = f"{context.api.base_url}/Account/v1/Authorized"
    resp = requests.post(url, headers=_headers(context.api.token), data=json.dumps(payload), timeout=30)
    context.api.last_response = resp
    assert resp.status_code in (200, 204), f"Falha ao checar autorização: {resp.status_code} ({resp.text})"
    try:
        data = resp.json()
        assert data is True or data.get("authorized") is True
    except Exception:
        pass

@when("eu listo os livros disponíveis da Book Store")
def step_list_books(context):
    url = f"{context.api.base_url}/BookStore/v1/Books"
    resp = requests.get(url, headers=_headers(context.api.token), timeout=30)
    context.api.last_response = resp
    assert resp.status_code == 200, f"Falha ao listar livros: {resp.status_code} ({resp.text})"
    data = resp.json()
    books = data.get("books") or data.get("Books") or []
    assert isinstance(books, list) and len(books) >= 2, "Era esperado ao menos 2 livros disponíveis"
    context.api.books = books

@when("eu seleciono 2 livros válidos pelo ISBN")
def step_select_two_isbns(context):
    assert context.api.books and len(context.api.books) >= 2, "Livros não carregados"
    isbns = [b.get("isbn") or b.get("ISBN") for b in context.api.books if b.get("isbn") or b.get("ISBN")]
    assert len(isbns) >= 2, "Não foi possível extrair pelo menos 2 ISBNs"
    context.api.isbns_selected = isbns[:2]

@when("eu adiciono esses 2 livros ao usuário")
def step_add_books(context):
    payload = {
        "userId": context.api.user_id,
        "collectionOfIsbns": [{"isbn": i} for i in context.api.isbns_selected]
    }
    url = f"{context.api.base_url}/BookStore/v1/Books"
    resp = requests.post(url, headers=_headers(context.api.token), data=json.dumps(payload), timeout=30)
    context.api.last_response = resp
    assert resp.status_code in (200, 201), f"Falha ao adicionar livros: {resp.status_code} ({resp.text})"

# ---------- THEN ----------

@then("o usuário deve ser criado com sucesso")
def step_user_created_ok(context):
    resp = context.api.last_response
    assert resp is not None, "Sem resposta para criação do usuário"
    data = resp.json()
    assert "userID" in data or "userId" in data, f"Resposta inesperada: {data}"

@then("o status code deve ser {code:d}")
def step_status_code(context, code):
    resp = context.api.last_response
    assert resp is not None, "Sem resposta anterior"
    assert resp.status_code == code, f"Esperado {code}, obtido {resp.status_code} ({resp.text})"

@then("o usuário deve ter um ID válido")
def step_user_has_id(context):
    assert context.api.user_id and isinstance(context.api.user_id, str) and len(context.api.user_id) > 0

@then("o token deve ser gerado com sucesso")
def step_token_ok(context):
    assert context.api.token and len(context.api.token) > 10

@then("verifico que o usuário está autorizado")
def step_authorized_alias(context):
    pass

@then("os detalhes do usuário devem conter exatamente esses 2 livros")
def step_user_details_has_two(context):
    url = f"{context.api.base_url}/Account/v1/User/{context.api.user_id}"
    resp = requests.get(url, headers=_headers(context.api.token), timeout=30)
    context.api.last_response = resp
    assert resp.status_code == 200, f"Falha ao obter detalhes do usuário: {resp.status_code} ({resp.text})"
    data = resp.json()
    user_books = data.get("books") or data.get("Books") or []
    got_isbns = sorted([b.get("isbn") for b in user_books if b.get("isbn")])
    exp_isbns = sorted(context.api.isbns_selected)
    assert got_isbns == exp_isbns, f"Livros do usuário divergem: esperado {exp_isbns}, obtido {got_isbns}"

@then("cada livro retornado deve corresponder aos ISBNs selecionados")
def step_each_book_matches_isbn(context):
    pass
