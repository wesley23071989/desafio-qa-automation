"""
Gerenciador do WebDriver
"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from config.settings import BROWSER, HEADLESS, IMPLICIT_WAIT


class DriverManager:
    """Classe para gerenciar o WebDriver"""
    
    def __init__(self):
        self.driver = None
    
    def get_driver(self):
        """Inicializa e retorna o WebDriver"""
        if self.driver is None:
            if BROWSER.lower() == "chrome":
                self.driver = self._setup_chrome_driver()
            else:
                raise ValueError(f"Browser {BROWSER} não suportado")
            
            self.driver.implicitly_wait(IMPLICIT_WAIT)
            self.driver.maximize_window()
        
        return self.driver
    
    def _setup_chrome_driver(self):
        """Configura o ChromeDriver"""
        options = Options()
        
        if HEADLESS:
            options.add_argument("--headless")
        
        # Configurações para estabilidade
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--headless")  # Modo headless para velocidade
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-web-security")
        options.add_argument("--allow-running-insecure-content")
        options.add_argument("--disable-extensions")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        # Configurações de timeout
        options.add_argument("--page-load-strategy=normal")
        options.add_argument("--disable-background-timer-throttling")
        options.add_argument("--disable-renderer-backgrounding")
        options.add_argument("--disable-backgrounding-occluded-windows")
        
        try:
            # Tentar ChromeDriver do sistema primeiro (mais estável)
            driver = webdriver.Chrome(options=options)
            driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            return driver
        except Exception as e:
            print(f"Erro ao usar ChromeDriver do sistema: {e}")
            # Fallback: tentar ChromeDriverManager
            try:
                service = Service(ChromeDriverManager().install())
                driver = webdriver.Chrome(service=service, options=options)
                driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
                return driver
            except Exception as e2:
                print(f"Erro ao usar ChromeDriverManager: {e2}")
                raise Exception("Não foi possível configurar o ChromeDriver. Verifique se o Chrome está instalado.")
    
    def quit_driver(self):
        """Fecha o WebDriver"""
        if self.driver:
            self.driver.quit()
            self.driver = None
