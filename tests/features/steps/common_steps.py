"""
Steps comuns para todos os features - Seguindo EXATAMENTE o desafio
"""
import time
from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@given('que estou no site https://demoqa.com/')
def step_navigate_to_demoqa(context):
    """Navega para o site demoqa.com"""
    context.driver.get("https://demoqa.com/")
    WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".card-body"))
    )
