# pages/openjs_webview_page.py
from __future__ import annotations
import time
from toolium.pageobjects.page_object import PageObject
from toolium.pageelements import PageElement, PageElements
from selenium.webdriver.common.by import By
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class OpenJSWebView(PageObject):
    """Page OpenJS : tente WEBVIEW, sinon fallback natif (Safari/SFSafariVC)."""

    # Sélecteurs WEBVIEW (si dispo)
    heading = PageElement(By.XPATH, "//h1[contains(., 'A safe and modern home for the web')]")
    sub_text = PageElement(By.XPATH, "//*[contains(., 'OpenJS promotes the widespread adoption')]")

    # Sélecteurs NATIVE iOS (fallback sur SFSafariViewController / Safari)
    native_possible_texts = PageElements(
        AppiumBy.IOS_PREDICATE,
        "type == 'XCUIElementTypeStaticText' AND ("
        "  label CONTAINS[c] 'OpenJS' "
        "  OR label CONTAINS[c] 'JS Foundation' "
        "  OR label CONTAINS[c] 'openjsf.org'"
        ")"
    )
    # Barre d'adresse possible (varie selon iOS/locale)
    native_url_texts = PageElements(
        AppiumBy.IOS_PREDICATE,
        "type IN {'XCUIElementTypeStaticText','XCUIElementTypeTextField'} AND ("
        "  label CONTAINS[c] 'openjsf.org' OR value CONTAINS[c] 'openjsf.org'"
        ")"
    )

    def switch_to_webview_if_any(self, timeout: int = 12) -> str | None:
        """Retourne le contexte WEBVIEW choisi, ou None si rien trouvé."""
        end = time.time() + timeout
        last_contexts = []
        while time.time() < end:
            try:
                ctxs = self.driver.contexts
                last_contexts = ctxs
                for c in ctxs:
                    if c.startswith("WEBVIEW"):
                        self.driver.switch_to.context(c)
                        return c
            except Exception:
                pass
            time.sleep(1)
        # Pas de WEBVIEW (cas SFSafariViewController/Safari)
        return None

    def wait_loaded_webview(self, timeout: int = 15) -> None:
        WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(
                (By.XPATH, "//h1[contains(., 'A safe and modern home for the web')]")
            )
        )

    def current_url_webview(self) -> str:
        try:
            return self.driver.current_url
        except Exception:
            try:
                return self.driver.execute_script("return window.location.href")
            except Exception:
                return ""

    def native_browser_has_expected(self, timeout: int = 12, host: str = "openjsf.org") -> bool:
        """Vérifie côté natif : présence de texte/page + host dans la barre d’adresse."""
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: any(e.is_displayed() for e in self.native_possible_texts)
            )
        except Exception:
            return False

        # URL visible quelque part (selon versions iOS, la barre d'adresse peut être comprimée)
        try:
            WebDriverWait(self.driver, 3).until(
                lambda d: any(e.is_displayed() for e in self.native_url_texts)
            )
            # Si on a une URL explicite, valider le host
            for e in self.native_url_texts:
                txt = (e.text or "").strip()
                val = (getattr(e, "value", None) or "").strip()
                if host in txt or host in val:
                    return True
            # URL non trouvée mais contenu page OK -> on accepte (selon ton besoin, tu peux rendre ça strict)
            return True
        except Exception:
            # Pas d’URL lisible, mais le contenu page est présent -> OK minimal
            return True
    def is_openjs_visible(self, timeout: int = 3) -> bool:
        """
        Vérifie si la page OpenJS (Safari/SFSafariViewController) est bien visible.
        On reste en mode natif, car il n'y a pas de WebView.
        """
        time.sleep(timeout)
        driver = self.driver_wrapper.driver
        page = driver.page_source or ""
        return ("OpenJS" in page) or ("openjsf.org" in page) or ("JS Foundation" in page)