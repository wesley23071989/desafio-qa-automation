"""
Page Object para a página inicial do DemoQA
"""
from selenium.webdriver.common.by import By
from page_objects.base_page import BasePage


class DemoQAHomePage(BasePage):
    """Page Object para a página inicial do DemoQA"""
    
    # Locators
    FORMS_SECTION = (By.XPATH, "//h5[text()='Forms']")
    ALERTS_FRAME_WINDOWS_SECTION = (By.XPATH, "//h5[text()='Alerts, Frame & Windows']")
    ELEMENTS_SECTION = (By.XPATH, "//h5[text()='Elements']")
    WIDGETS_SECTION = (By.XPATH, "//h5[text()='Widgets']")
    INTERACTIONS_SECTION = (By.XPATH, "//h5[text()='Interactions']")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://demoqa.com/"
    
    def navigate_to_home(self):
        """Navega para a página inicial"""
        self.driver.get(self.url)
        return self
    
    def click_forms_section(self):
        """Clica na seção Forms"""
        self.click_element(self.FORMS_SECTION)
        return self
    
    def click_alerts_frame_windows_section(self):
        """Clica na seção Alerts, Frame & Windows"""
        self.click_element(self.ALERTS_FRAME_WINDOWS_SECTION)
        return self
    
    def click_elements_section(self):
        """Clica na seção Elements"""
        self.click_element(self.ELEMENTS_SECTION)
        return self
    
    def click_widgets_section(self):
        """Clica na seção Widgets"""
        self.click_element(self.WIDGETS_SECTION)
        return self
    
    def click_interactions_section(self):
        """Clica na seção Interactions"""
        self.click_element(self.INTERACTIONS_SECTION)
        return self
    
    def is_page_loaded(self):
        """Verifica se a página carregou corretamente"""
        try:
            # Verificar se pelo menos uma seção está presente
            return (self.is_element_present(self.FORMS_SECTION) or 
                   self.is_element_present(self.ELEMENTS_SECTION) or
                   self.is_element_present(self.WIDGETS_SECTION))
        except:
            return False
