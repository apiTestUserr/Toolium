from behave import given, when, then
from pages.swipe_page import SwipePage  # <-- corrige l'import si ton arbo diffère
from pages.openjs_webview_page import OpenJSWebView
import time 

@given("que l'application est ouverte")
def step_app_open(context):
    # On réutilise le wrapper que tu crées dans environment.py
    # Ici pas d’action : la session est déjà montée dans before_all
    pass

@when('j\'ouvre l\'onglet "Swipe"')
def step_open_swipe_tab(context):
    context.swipe = SwipePage(context.driver_wrapper)
    context.swipe.open_tab()

@when('je swipe horizontalement jusqu\'à voir la carte "JS.FOUNDATION"')
def step_swipe_until_js(context):
    context.swipe.swipe_until_js_visible()

@when('je clique sur la carte "JS.FOUNDATION"')
def step_click_js(context):
    context.swipe.click_js_card()

@then('je vois la description contenant "The JS Foundation is host to projects"')
def step_check_desc(context):
    assert context.swipe.description_visible(), "La description JS Foundation n'est pas visible"


@then('la page OpenJS s\'affiche et l\'URL contient "{expected_host}"')
def step_verify_openjs_page(context, expected_host):
    web = OpenJSWebView(context.driver_wrapper)

    ctx = web.switch_to_webview_if_any(timeout=12)
    if ctx:
        # Cas HYBRIDE pur : vrai contexte WEBVIEW
        web.wait_loaded_webview()
        url = web.current_url_webview()
        assert expected_host in url, f"URL inattendue: '{url}' (attendu: contient '{expected_host}')"
    else:
        # Cas SFSafariViewController / Safari : rester en NATIVE_APP
        ok = web.native_browser_has_expected(timeout=12, host=expected_host)
        assert ok, "La page OpenJS n'a pas été détectée côté natif (Safari/SFSafariViewController)."


@then("la page OpenJS s'affiche")
def step_verify_openjs_native(context):

    page = OpenJSWebView(context.driver_wrapper)
    assert page.is_openjs_visible(), \
        "La page OpenJS ne semble pas visible (aucun indicateur trouvé dans l'UI native)."