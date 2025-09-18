"""
Configurações do projeto
"""
import os
from pathlib import Path

# Diretórios
BASE_DIR = Path(__file__).parent.parent
REPORTS_DIR = BASE_DIR / "reports"
DATA_DIR = BASE_DIR / "data"
UPLOAD_FILE = BASE_DIR / "upload_file.txt"

# URLs
DEMOQA_BASE_URL = "https://demoqa.com"
API_BASE_URL = "https://demoqa.com"

# Configurações do Selenium
BROWSER = "chrome"
HEADLESS = False
IMPLICIT_WAIT = 10
EXPLICIT_WAIT = 20

# Configurações de Teste
SCREENSHOT_ON_FAILURE = True
ALLURE_RESULTS_DIR = REPORTS_DIR / "allure-results"
HTML_REPORT_DIR = REPORTS_DIR / "html"

# Configurações de API
API_TIMEOUT = 30
MAX_RETRIES = 3

# Dados de Teste
TEST_USER = {
    "userName": "test_user_123",
    "password": "TestPassword123!",
    "email": "test@example.com"
}

# Configurações de Relatório
ALLURE_TITLE = "Desafio QA Automation - Accenture"
ALLURE_DESCRIPTION = "Relatório de execução dos testes de automação"
