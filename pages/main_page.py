import allure

from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from data import MAIN_PAGE_URL


class MainPage(BasePage):

    @allure.step('Открываем главную страницу')
    def open(self):
        self.driver.get(MAIN_PAGE_URL)

    @allure.step('Принимаем куки')
    def accept_cookies(self):
        self.click_element(MainPageLocators.COOKIE_BUTTON)

    @allure.step('Нажимаем кнопку «Заказать» вверху страницы')
    def click_order_button_top(self):
        self.click_element(MainPageLocators.ORDER_BUTTON_TOP)

    @allure.step('Нажимаем кнопку «Заказать» внизу страницы')
    def click_order_button_bottom(self):
        self.scroll_to_element(MainPageLocators.ORDER_BUTTON_BOTTOM)
        self.click_element(MainPageLocators.ORDER_BUTTON_BOTTOM)

    @allure.step('Нажимаем на вопрос #{index} в FAQ')
    def click_faq_question(self, index):
        locator = MainPageLocators.faq_question(index)
        self.scroll_and_click(locator)

    @allure.step('Получаем текст ответа #{index} в FAQ')
    def get_faq_answer_text(self, index):
        locator = MainPageLocators.faq_answer(index)
        return self.find_element(locator).text

    @allure.step('Нажимаем на логотип «Самокат»')
    def click_scooter_logo(self):
        self.click_element(MainPageLocators.SCOOTER_LOGO)

    @allure.step('Нажимаем на логотип «Яндекс»')
    def click_yandex_logo(self):
        self.click_element(MainPageLocators.YANDEX_LOGO)

    @allure.step('Кликаем логотип «Яндекс» и переключаемся на новую вкладку')
    def open_yandex_in_new_tab(self):
        self.click_yandex_logo()
        self.wait_for_new_tab_and_switch()
        self.wait_until_url_is_loaded()

    @allure.step('Проверяем, что текущий URL совпадает с ожидаемым')
    def is_current_url_equal_to(self, expected_url):
        return self.get_current_url() == expected_url

    @allure.step('Проверяем, что текущий URL содержит одну из подстрок: {expected_parts}')
    def is_current_url_contains_any(self, *expected_parts):
        return self.url_contains_any(*expected_parts)
