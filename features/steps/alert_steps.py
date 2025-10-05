from behave import when, then
from pages.testapp_alerts_page import TestAppAlertsPage

@when('je clique sur "show alert"')
def step_click_show_alert(context):
    context.alerts = TestAppAlertsPage(context.driver_wrapper)
    context.alerts.tap_show_alert()

@then('je vois une alerte avec le titre "Cool title" et le message "this alert is so cool."')
def step_verify_alert_text(context):
    title = context.alerts.get_alert_title()
    message = context.alerts.get_alert_message()
    assert title == "Cool title", f"Titre inattendu: {title!r}"
    assert message == "this alert is so cool.", f"Message inattendu: {message!r}"

@then('je ferme l\'alerte en cliquant sur "OK"')
def step_close_alert(context):
    context.alerts.accept_alert()
