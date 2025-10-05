from appium.webdriver.common.appiumby import AppiumBy
from toolium.pageobjects.page_object import PageObject
from toolium.pageelements import InputText, Button, PageElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestAppHomePage(PageObject):
    # Locators réels de la TestApp Appium
    a_field = InputText(AppiumBy.ACCESSIBILITY_ID, 'IntegerA')
    b_field = InputText(AppiumBy.ACCESSIBILITY_ID, 'IntegerB')
    sum_button = Button(AppiumBy.ACCESSIBILITY_ID, 'ComputeSumButton')
    answer = PageElement(AppiumBy.ACCESSIBILITY_ID, 'Answer')

    def __init__(self, driver_wrapper=None):
        super().__init__(driver_wrapper)

    def wait_until_loaded(self):
        """Attendre que la page soit chargée"""
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, 'IntegerA'))
        )
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, 'IntegerB'))
        )

    def is_loaded(self) -> bool:
        return self.a_field.is_visible() and self.b_field.is_visible()

    def sum(self, a: str, b: str) -> None:
        self.a_field.text = a
        self.b_field.text = b
        self.sum_button.click()
        
        # Attendre le résultat
        WebDriverWait(self.driver, 10).until(
            lambda driver: self.answer.text != ""
        )

    def get_result(self) -> str:
        return self.answer.text