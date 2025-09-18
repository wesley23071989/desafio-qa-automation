"""
Steps para Practice Form BDD - Seguindo EXATAMENTE o desafio
"""
import time
from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from faker import Faker

fake = Faker()


@when('eu escolho a opção Forms na página inicial')
def step_choose_forms_option(context):
    """Escolhe a opção Forms na página inicial"""
    # Remove ads que podem interceptar
    context.driver.execute_script("""
        var ads = document.querySelectorAll('iframe[id*="google_ads"], div[id*="google_ads"], .adsbygoogle');
        ads.forEach(function(ad) { ad.remove(); });
    """)
    
    forms_card = WebDriverWait(context.driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//h5[text()='Forms']"))
    )
    context.driver.execute_script("arguments[0].scrollIntoView(true);", forms_card)
    time.sleep(1)
    context.driver.execute_script("arguments[0].click();", forms_card)

@when('clico no submenu Practice Form')
def step_click_practice_form_submenu(context):
    """Clica no submenu Practice Form"""
    practice_form_link = WebDriverWait(context.driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//span[text()='Practice Form']"))
    )
    context.driver.execute_script("arguments[0].click();", practice_form_link)
    
    # Aguarda a página carregar
    WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.ID, "firstName"))
    )

@when('preencho todo o formulário com valores aleatórios')
def step_fill_complete_form_random_data(context):
    """Preenche TODO o formulário com valores aleatórios"""
    # Remove ads novamente na página do formulário
    context.driver.execute_script("""
        var ads = document.querySelectorAll('iframe[id*="google_ads"], div[id*="google_ads"], .adsbygoogle');
        ads.forEach(function(ad) { ad.remove(); });
    """)
    
    context.form_data = {
        'first_name': fake.first_name(),
        'last_name': fake.last_name(),
        'email': fake.email(),
        'mobile': fake.numerify('##########'),
        'current_address': fake.address(),
        'state': 'NCR',
        'city': 'Delhi'
    }
    
    # Preenche campos obrigatórios
    context.driver.find_element(By.ID, "firstName").send_keys(context.form_data['first_name'])
    context.driver.find_element(By.ID, "lastName").send_keys(context.form_data['last_name'])
    context.driver.find_element(By.ID, "userEmail").send_keys(context.form_data['email'])
    
    # Seleciona gênero usando JavaScript
    gender_label = context.driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']")
    context.driver.execute_script("arguments[0].click();", gender_label)
    
    context.driver.find_element(By.ID, "userNumber").send_keys(context.form_data['mobile'])
    
    # Data de nascimento
    try:
        date_input = context.driver.find_element(By.ID, "dateOfBirthInput")
        context.driver.execute_script("arguments[0].click();", date_input)
        time.sleep(1)
        date_input.clear()
        date_input.send_keys("15 Jan 1990")
        date_input.send_keys(Keys.ENTER)
    except Exception as e:
        print(f"Erro ao preencher data: {e}")
        context.driver.execute_script("document.getElementById('dateOfBirthInput').value = '15 Jan 1990';")
    
    # Subjects
    try:
        subjects_input = context.driver.find_element(By.ID, "subjectsInput")
        subjects_input.send_keys("Math")
        time.sleep(1)
        subjects_input.send_keys(Keys.ENTER)
    except Exception as e:
        print(f"Erro ao preencher subjects: {e}")
    
    # Hobbies
    try:
        hobby_label = context.driver.find_element(By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']")
        context.driver.execute_script("arguments[0].click();", hobby_label)
    except Exception as e:
        print(f"Erro ao preencher hobbies: {e}")
    
    # Endereço atual
    context.driver.find_element(By.ID, "currentAddress").send_keys(context.form_data['current_address'])
    
    # State e City usando JavaScript
    try:
        # State
        state_dropdown = context.driver.find_element(By.ID, "state")
        context.driver.execute_script("arguments[0].click();", state_dropdown)
        time.sleep(1)
        ncr_option = context.driver.find_element(By.XPATH, "//div[text()='NCR']")
        context.driver.execute_script("arguments[0].click();", ncr_option)
        
        # City
        time.sleep(1)
        city_dropdown = context.driver.find_element(By.ID, "city")
        context.driver.execute_script("arguments[0].click();", city_dropdown)
        time.sleep(1)
        delhi_option = context.driver.find_element(By.XPATH, "//div[text()='Delhi']")
        context.driver.execute_script("arguments[0].click();", delhi_option)
    except Exception as e:
        print(f"Erro ao preencher state/city: {e}")

@when('faço upload de um arquivo .txt')
def step_upload_txt_file(context):
    """Faz upload de um arquivo .txt conforme especificado no desafio"""
    try:
        file_input = context.driver.find_element(By.ID, "uploadPicture")
        file_path = "C:\\Users\\wesle\\Documents\\DesafioQA\\desafioqa_python\\upload_file.txt"
        file_input.send_keys(file_path)
        time.sleep(1)
    except Exception as e:
        print(f"Erro no upload do arquivo .txt: {e}")

@when('submeto o formulário')
def step_submit_form(context):
    """Submete o formulário"""
    submit_button = context.driver.find_element(By.ID, "submit")
    context.driver.execute_script("arguments[0].scrollIntoView(true);", submit_button)
    time.sleep(1)
    context.driver.execute_script("arguments[0].click();", submit_button)

@then('um popup deve ser aberto após o submit')
def step_verify_popup_opened_after_submit(context):
    """Verifica se um popup foi aberto após o submit"""
    try:
        popup = WebDriverWait(context.driver, 20).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, ".modal-dialog"))
        )
        assert popup.is_displayed(), "Popup não foi aberto após o submit"
        
        # Verifica se o popup contém dados do formulário
        modal_body = context.driver.find_element(By.CSS_SELECTOR, ".modal-body")
        modal_text = modal_body.text
        
        # Verifica se pelo menos o nome está presente
        assert context.form_data['first_name'] in modal_text, f"Nome '{context.form_data['first_name']}' não encontrado no popup"
        
    except Exception as e:
        assert False, f"Popup não foi aberto após o submit: {e}"

@then('eu devo conseguir fechar o popup')
def step_close_popup_after_submit(context):
    """Fecha o popup após verificação"""
    try:
        close_button = WebDriverWait(context.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "closeLargeModal"))
        )
        context.driver.execute_script("arguments[0].click();", close_button)
        
        # Aguarda o popup desaparecer
        WebDriverWait(context.driver, 10).until(
            EC.invisibility_of_element_located((By.CSS_SELECTOR, ".modal-dialog"))
        )
        
        print(" Popup fechado com sucesso!")
        
    except Exception as e:
        print(f"Erro ao fechar popup: {e}")
        assert False, f"Não foi possível fechar o popup: {e}"