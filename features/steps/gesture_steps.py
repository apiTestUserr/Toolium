# features/steps/gesture_steps.py
from behave import given, when, then
from pages.testapp_gesture_page import TestGesturePage

@when('j’ouvre l’écran "Test Gesture"')
def step_open_test_gesture(context):
    context.gesture = TestGesturePage(context.driver_wrapper)
    context.gesture.open()
    context.gesture.wait_until_loaded()

@then("l’écran Test Gesture est affiché")
def step_is_loaded(context):
    assert context.gesture.is_loaded(), "L’écran Test Gesture n’est pas visible"

@when('je fais un swipe {direction} sur la carte')
def step_swipe(context, direction):
    # direction attendu: left/right/up/down
    context.gesture.swipe_on_map(direction.strip())

@then("l’écran Test Gesture reste visible")
def step_still_visible(context):
    assert context.gesture.is_loaded(), "Après le swipe, l’écran Test Gesture n’est plus visible"
