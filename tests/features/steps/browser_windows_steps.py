"""
Steps para Browser Windows BDD - Seguindo EXATAMENTE o desafio
"""
import time
from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@when('eu escolho a opção Alerts, Frame & Windows na página inicial')
def step_choose_alerts_frame_windows(context):
    """Escolhe a opção Alerts, Frame & Windows na página inicial"""
    # Remove ads que podem interceptar
    context.driver.execute_script("""
        var ads = document.querySelectorAll('iframe[id*="google_ads"], div[id*="google_ads"], .adsbygoogle');
        ads.forEach(function(ad) { ad.remove(); });
    """)
    
    alerts_card = WebDriverWait(context.driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//h5[text()='Alerts, Frame & Windows']"))
    )
    context.driver.execute_script("arguments[0].scrollIntoView(true);", alerts_card)
    time.sleep(1)
    context.driver.execute_script("arguments[0].click();", alerts_card)

@when('clico no submenu Browser Windows')
def step_click_browser_windows_submenu(context):
    """Clica no submenu Browser Windows"""
    browser_windows_link = WebDriverWait(context.driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//span[text()='Browser Windows']"))
    )
    context.driver.execute_script("arguments[0].click();", browser_windows_link)
    
    # Aguarda a página carregar
    WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.ID, "windowButton"))
    )

@when('clico no botão New Window')
def step_click_new_window_button(context):
    """Clica no botão New Window"""
    context.original_window = context.driver.current_window_handle
    
    new_window_button = context.driver.find_element(By.ID, "windowButton")
    context.driver.execute_script("arguments[0].click();", new_window_button)
    time.sleep(2)

@then('uma nova janela deve ser aberta')
def step_verify_new_window_opened(context):
    """Verifica se uma nova janela foi aberta"""
    WebDriverWait(context.driver, 10).until(lambda d: len(d.window_handles) > 1)
    assert len(context.driver.window_handles) > 1, "Nova janela não foi aberta"
    
    # Muda para a nova janela
    for handle in context.driver.window_handles:
        if handle != context.original_window:
            context.driver.switch_to.window(handle)
            break

@then('devo validar a mensagem "This is a sample page"')
def step_validate_sample_page_message(context):
    """Valida a mensagem 'This is a sample page' conforme especificado no desafio"""
    expected_message = "This is a sample page"
    
    # Aguarda com múltiplas tentativas
    max_attempts = 5
    for attempt in range(max_attempts):
        try:
            # Aguarda a página carregar
            WebDriverWait(context.driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
            
            # Verifica se a mensagem está presente
            page_text = context.driver.find_element(By.TAG_NAME, "body").text
            if expected_message in page_text:
                print(f" Mensagem '{expected_message}' validada com sucesso!")
                return
                
            # Se não encontrou, aguarda e tenta novamente
            time.sleep(3)
            if attempt < max_attempts - 1:
                context.driver.refresh()
                
        except Exception as e:
            if attempt == max_attempts - 1:
                assert False, f"Não foi possível validar a mensagem '{expected_message}' após {max_attempts} tentativas: {e}"
            print(f"Tentativa {attempt + 1} falhou, tentando novamente...")
            time.sleep(2)
    
    assert False, f"Mensagem '{expected_message}' não encontrada após {max_attempts} tentativas"

@then('devo fechar a nova janela aberta')
def step_close_new_window_opened(context):
    """Fecha a nova janela aberta"""
    try:
        # Fecha a janela atual (nova janela)
        context.driver.close()
        time.sleep(1)
        
        # Volta para a janela original
        context.driver.switch_to.window(context.original_window)
        
        # Verifica se voltou para a janela original
        assert len(context.driver.window_handles) == 1, "Nova janela não foi fechada corretamente"
        
        print(" Nova janela fechada com sucesso!")
        
    except Exception as e:
        assert False, f"Erro ao fechar a nova janela: {e}"