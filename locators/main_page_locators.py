from selenium.webdriver.common.by import By


class MainPageLocators:
    # Кнопка «Заказать» вверху страницы
    ORDER_BUTTON_TOP = (By.CSS_SELECTOR, '.Header_Nav__AGCXC .Button_Button__ra12g')
    # Кнопка «Заказать» внизу страницы
    ORDER_BUTTON_BOTTOM = (By.CSS_SELECTOR, '.Home_FinishButton__1_cWm .Button_Button__ra12g')
    # Логотип «Самокат»
    SCOOTER_LOGO = (By.CSS_SELECTOR, 'a.Header_LogoScooter__3lsAR')
    # Логотип «Яндекс»
    YANDEX_LOGO = (By.CSS_SELECTOR, 'a.Header_LogoYandex__3TSOI')
    # Кнопка принятия куки
    COOKIE_BUTTON = (By.XPATH, "//button[text()='да все привыкли']")

    @staticmethod
    def faq_question(index):
        return By.ID, f'accordion__heading-{index}'

    @staticmethod
    def faq_answer(index):
        return By.ID, f'accordion__panel-{index}'
