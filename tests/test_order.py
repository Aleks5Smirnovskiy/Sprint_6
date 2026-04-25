import allure
import pytest

from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import MAIN_PAGE_URL, DZEN_URL, ORDER_DATA_SET_1, ORDER_DATA_SET_2


class TestOrderScooter:

    @allure.title('Заказ самоката через кнопку «{button_position}»')
    @allure.description('Позитивный сценарий заказа самоката: заполнение формы и подтверждение')
    @pytest.mark.parametrize(
        'button_position, order_data',
        [
            ('top', ORDER_DATA_SET_1),
            ('bottom', ORDER_DATA_SET_2),
        ],
        ids=['top_button_dataset_1', 'bottom_button_dataset_2']
    )
    def test_order_scooter(self, driver, button_position, order_data):
        main_page = MainPage(driver)
        main_page.open()
        main_page.accept_cookies()

        if button_position == 'top':
            main_page.click_order_button_top()
        else:
            main_page.click_order_button_bottom()

        order_page = OrderPage(driver)
        order_page.fill_order_form_step_one(
            name=order_data['name'],
            surname=order_data['surname'],
            address=order_data['address'],
            metro=order_data['metro'],
            phone=order_data['phone'],
        )
        order_page.fill_order_form_step_two(
            date=order_data['date'],
            rental_period=order_data['rental_period'],
            color=order_data['color'],
            comment=order_data['comment'],
        )

        success_text = order_page.get_success_modal_text()
        assert 'Заказ оформлен' in success_text

    @allure.title('Переход на главную по клику на логотип «Самокат»')
    def test_scooter_logo_redirect(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.accept_cookies()
        main_page.click_order_button_top()

        main_page.click_scooter_logo()

        assert driver.current_url == MAIN_PAGE_URL

    @allure.title('Переход на Дзен по клику на логотип «Яндекс»')
    def test_yandex_logo_redirect(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.accept_cookies()

        main_page.click_yandex_logo()

        # Переключаемся на новую вкладку
        from selenium.webdriver.support.wait import WebDriverWait
        WebDriverWait(driver, 10).until(lambda d: len(d.window_handles) > 1)
        driver.switch_to.window(driver.window_handles[1])

        WebDriverWait(driver, 15).until(lambda d: d.current_url != '' and d.current_url != 'about:blank')
        assert DZEN_URL in driver.current_url or 'ya.ru' in driver.current_url
