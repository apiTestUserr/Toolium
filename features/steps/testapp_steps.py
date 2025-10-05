from behave import given, when, then
from pages.testapp_home_pageee import TestAppHomePage

@given("que TestApp est ouverte")
def step_app_ouverte(context):
    context.page = TestAppHomePage(context.driver_wrapper)
    context.page.wait_until_loaded()
    assert context.page.is_loaded(), "L'écran principal de TestApp n'est pas chargé"

@when("je saisis 2 et 3 et je calcule")
def step_je_calcule(context):
    context.page.sum("2", "6")

@then("je vois le résultat 5")
def step_verific_resultat(context):
    assert context.page.get_result() == "8", f"Résultat inattendu: {context.page.get_result()}"