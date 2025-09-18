"""
Cliente para requisições API
"""
import requests
import json
from typing import Dict, Any, Optional
from config.settings import API_BASE_URL, API_TIMEOUT, MAX_RETRIES


class APIClient:
    """Cliente para interações com APIs"""
    
    def __init__(self):
        self.base_url = API_BASE_URL
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        })
        self.last_status_code = None
    
    def post(self, endpoint: str, data: Dict[str, Any] = None, headers: Dict[str, str] = None) -> requests.Response:
        """Método POST"""
        url = f"{self.base_url}{endpoint}"
        return self._make_request('POST', url, json=data, headers=headers)
    
    def get(self, endpoint: str, params: Dict[str, Any] = None, headers: Dict[str, str] = None) -> requests.Response:
        """Método GET"""
        url = f"{self.base_url}{endpoint}"
        return self._make_request('GET', url, params=params, headers=headers)
    
    def delete(self, endpoint: str) -> requests.Response:
        """Método DELETE"""
        url = f"{self.base_url}{endpoint}"
        return self._make_request('DELETE', url)
    
    def _make_request(self, method: str, url: str, **kwargs) -> requests.Response:
        """Executa requisição com retry"""
        for attempt in range(MAX_RETRIES):
            try:
                # Separar headers dos outros kwargs
                headers = kwargs.pop('headers', None)
                if headers:
                    # Criar uma cópia da sessão para não modificar a original
                    session = requests.Session()
                    session.headers.update(self.session.headers)
                    session.headers.update(headers)
                    response = session.request(method, url, timeout=API_TIMEOUT, **kwargs)
                else:
                    response = self.session.request(method, url, timeout=API_TIMEOUT, **kwargs)
                
                self.last_status_code = response.status_code
                response.raise_for_status()
                return response
            except requests.exceptions.RequestException as e:
                if attempt == MAX_RETRIES - 1:
                    raise e
                print(f"Tentativa {attempt + 1} falhou: {e}")
    
    def create_user(self, user_data: Dict[str, Any]) -> Dict[str, Any]:
        """Cria um novo usuário"""
        response = self.post('/Account/v1/User', user_data)
        return response.json()
    
    def generate_token(self, credentials: Dict[str, str]) -> Dict[str, Any]:
        """Gera token de acesso"""
        response = self.post('/Account/v1/GenerateToken', credentials)
        return response.json()
    
    def authorize_user(self, credentials: Dict[str, str]) -> bool:
        """Verifica se usuário está autorizado"""
        response = self.post('/Account/v1/Authorized', credentials)
        return response.json()
    
    def get_books(self) -> Dict[str, Any]:
        """Lista livros disponíveis"""
        response = self.get('/BookStore/v1/Books')
        return response.json()
    
    def add_books_to_user(self, user_id: str, isbn_list: list, token: str) -> Dict[str, Any]:
        """Adiciona livros ao usuário"""
        headers = {'Authorization': f'Bearer {token}'}
        data = {
            "userId": user_id,
            "collectionOfIsbns": [{"isbn": isbn} for isbn in isbn_list]
        }
        response = self.post('/BookStore/v1/Books', data, headers=headers)
        return response.json()
    
    def get_user_books(self, user_id: str, token: str) -> Dict[str, Any]:
        """Lista livros do usuário"""
        headers = {'Authorization': f'Bearer {token}'}
        response = self.get(f'/Account/v1/User/{user_id}', headers=headers)
        return response.json()
    
    def get_user(self, user_id: str) -> Dict[str, Any]:
        """Busca usuário por ID"""
        response = self.get(f'/Account/v1/User/{user_id}')
        return response.json()
    
    def update_user(self, user_id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Atualiza usuário"""
        response = self.put(f'/Account/v1/User/{user_id}', data)
        return response.json()
    
    def delete_user(self, user_id: str) -> Dict[str, Any]:
        """Deleta usuário"""
        response = self.delete(f'/Account/v1/User/{user_id}')
        return response.json()
