# pages/testapp_gesture_page.py
from appium.webdriver.common.appiumby import AppiumBy
from toolium.pageobjects.page_object import PageObject
from toolium.pageelements import Button, PageElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestGesturePage(PageObject):
    # Bouton sur l’écran d’accueil
    test_gesture_btn = Button(AppiumBy.ACCESSIBILITY_ID, "Test Gesture")

    # Deux repères visibles sur l’écran “Test Gesture”
    # (dans TestApp on voit un label “Legal” et le texte “NORTH AMERICA”)
    legal_label   = PageElement(AppiumBy.IOS_PREDICATE, "label == 'Legal'")
    north_america = PageElement(AppiumBy.IOS_PREDICATE, "label == 'NORTH AMERICA'")

    def __init__(self, driver_wrapper=None):
        super().__init__(driver_wrapper)

    # --- Navigation ---
    def open(self):
        """Ouvre l’écran Test Gesture depuis la page d’accueil."""
        self.test_gesture_btn.click()

    # --- Attentes / états ---
    def wait_until_loaded(self, timeout: int = 10):
        """Attend que la carte (ou repère) soit affichée."""
        WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(
                (AppiumBy.IOS_PREDICATE, "label == 'Legal'")
            )
        )

    def is_loaded(self) -> bool:
        return self.legal_label.is_visible()

    # --- Gestes de base ---
    def swipe_on_map(self, direction: str = "left"):
        """
        Fait un swipe sur la zone de carte.
        On utilise 'mobile: swipe' côté XCUITest, en ciblant le label 'NORTH AMERICA'
        (n’importe quel élément visible fonctionne).
        direction: 'left' | 'right' | 'up' | 'down'
        """
        # Choisit un élément solide de l’écran comme cible du geste
        target_el = self.north_america.web_element if self.north_america.is_present() else self.legal_label.web_element
        self.driver.execute_script(
            "mobile: swipe",
            {"element": target_el.id, "direction": direction}
        )
