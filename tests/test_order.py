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

        assert main_page.is_current_url_equal_to(MAIN_PAGE_URL)

    @allure.title('Переход на Дзен по клику на логотип «Яндекс»')
    def test_yandex_logo_redirect(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.accept_cookies()

        main_page.open_yandex_in_new_tab()

        assert main_page.is_current_url_contains_any(DZEN_URL, 'ya.ru')
