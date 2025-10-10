from appium.webdriver.common.appiumby import AppiumBy
from toolium.pageobjects.page_object import PageObject
from toolium.pageelements import PageElement, Button
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import time

class SwipePage(PageObject):
    # Onglet du bas
    tab_swipe = Button(AppiumBy.ACCESSIBILITY_ID, "Swipe")

    # Titre d'écran
    title_swipe_horizontal = PageElement(AppiumBy.IOS_PREDICATE, "label == 'Swipe horizontal'")

    # Carte JS (titre + description)
    js_title = Button(AppiumBy.IOS_PREDICATE, "label == 'JS.FOUNDATION'")
    js_desc  = PageElement(
        AppiumBy.IOS_PREDICATE,
        "type == 'XCUIElementTypeStaticText' AND label CONTAINS 'The JS Foundation is host'"
    )

    def wait_until_loaded(self, timeout: int = 10) -> None:
        WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located((AppiumBy.IOS_PREDICATE, "label == 'Swipe horizontal'"))
        )

    def open_tab(self) -> None:
        # Clique sur l’onglet Swipe si nécessaire
        if not self.title_swipe_horizontal.is_visible():
            self.tab_swipe.click()
        self.wait_until_loaded()

    def swipe_until_js_visible(self, max_swipes: int = 6) -> None:

        for _ in range(max_swipes):
            if self.js_title.is_visible():
                return
            # léger swipe vers la gauche (vers la prochaine carte)
            try:
                self.driver.execute_script("mobile: swipe", {"direction": "left"})
            except Exception:
                # fallback: petit scroll horizontal si swipe non supporté
                self.driver.execute_script("mobile: scroll", {"direction": "left"})
        # dernière vérif – si toujours pas visible on laisse échouer le step
        assert self.js_title.is_visible(), "La carte 'JS.FOUNDATION' n'est pas visible après les swipes"

    def click_js_card(self) -> None:
        self.js_title.click()
        time.sleep(10)

    def description_visible(self) -> bool:
        # La description est un texte long sous la carte
        print("helloooooooo")
        return self.js_desc.is_visible()
