from appium.webdriver.common.appiumby import AppiumBy
from toolium.pageobjects.page_object import PageObject
from toolium.pageelements import InputText, Button

class TestAppHomePage(PageObject):
    # Preparation des localisateurs 

    number_a = InputText(AppiumBy.ACCESSIBILITY_ID , 'IntegerA')
    number_b = InputText(AppiumBy.ACCESSIBILITY_ID , 'IntegerB')
    sum_btn = Button(AppiumBy.ACCESSIBILITY_ID, 'ComputeSumButton')


    # Le constructeur de la classe TestAppHomePage qui herite de la classe PageObject, d'ou le Super et d'ou l'appel du constructeur de la classe heritée

    def __init__(self, driver_wrapper=None, wait=False):
        super().__init__(driver_wrapper, wait)




