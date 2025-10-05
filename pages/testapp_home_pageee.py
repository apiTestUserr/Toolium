from appium.webdriver.common.appiumby import AppiumBy
from toolium.pageobjects.page_object import PageObject
from toolium.pageelements import InputText, Button, PageElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestAppHomePage(PageObject):
    a_field    = InputText(AppiumBy.ACCESSIBILITY_ID, 'IntegerA')
    b_field    = InputText(AppiumBy.ACCESSIBILITY_ID, 'IntegerB')
    sum_button = Button(AppiumBy.ACCESSIBILITY_ID, 'ComputeSumButton')
    answer     = PageElement(AppiumBy.ACCESSIBILITY_ID, 'Answer')

    def wait_until_loaded(self):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, 'IntegerA'))
        )
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, 'IntegerB'))
        )

    def is_loaded(self) -> bool:
        return self.a_field.is_visible() and self.b_field.is_visible()

    def sum(self, a: str, b: str) -> None:
        self.wait_until_loaded()
        # Nettoyer et saisir
        try: self.a_field.clear()
        except Exception: pass
        try: self.b_field.clear()
        except Exception: pass

        self.a_field.text = a
        self.b_field.text = b

        # Fermer le clavier s'il gêne
        try: self.driver.hide_keyboard()
        except Exception: pass

        self.sum_button.click()

        expected = str(int(a) + int(b))
        WebDriverWait(self.driver, 10).until(
            EC.text_to_be_present_in_element((AppiumBy.ACCESSIBILITY_ID, 'Answer'), expected)
        )

    def get_result(self) -> str:
        we = self.answer.web_element
        return we.text or we.get_attribute("value") or we.get_attribute("label") or ""
