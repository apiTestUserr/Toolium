from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from toolium.pageobjects.page_object import PageObject
from toolium.pageelements import Button

class TestAppAlertsPage(PageObject):
    # Bouton de l'écran principal qui déclenche l'alerte
    show_alert_btn = Button(AppiumBy.ACCESSIBILITY_ID, "show alert")

    def __init__(self, driver_wrapper=None):
        super().__init__(driver_wrapper)

    # ----- Actions UI -----
    def tap_show_alert(self):
        self.show_alert_btn.click()

    def wait_for_alert(self, timeout: int = 5):
        return WebDriverWait(self.driver, timeout).until(EC.alert_is_present())

    def get_alert_full_text(self) -> str:
        """Retourne 'Titre\nMessage' (format renvoyé par iOS)."""
        alert = self.wait_for_alert()
        return alert.text or ""

    def get_alert_title(self) -> str:
        text = self.get_alert_full_text()
        return text.split("\n", 1)[0] if text else ""

    def get_alert_message(self) -> str:
        text = self.get_alert_full_text()
        parts = text.split("\n", 1)
        return parts[1] if len(parts) > 1 else ""

    def accept_alert(self):
        """Ferme l’alerte avec OK; fallback si alert.accept() ne marche pas."""
        try:
            self.wait_for_alert().accept()
        except Exception:
            ok = self.driver.find_element(AppiumBy.IOS_PREDICATE, "name == 'OK'")
            ok.click()
