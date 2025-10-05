from behave import given, when, then
from pages.testapp_home_pageee import TestAppHomePage


@when("je saisis {a} et {b} et je calcule")
def step_je_calcule(context, a, b):
    context.page.sum(a, b)

@then("je vois le résultat {result}")
def step_verific_resultat(context, result):
    assert context.page.get_result() == result, \
        f"Résultat inattendu: {context.page.get_result()} au lieu de {result}"
