import allure
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators


class OrderPage(BasePage):

    @allure.step('Заполняем поле «Имя»: {name}')
    def set_name(self, name):
        self.find_element(OrderPageLocators.NAME_INPUT).send_keys(name)

    @allure.step('Заполняем поле «Фамилия»: {surname}')
    def set_surname(self, surname):
        self.find_element(OrderPageLocators.SURNAME_INPUT).send_keys(surname)

    @allure.step('Заполняем поле «Адрес»: {address}')
    def set_address(self, address):
        self.find_element(OrderPageLocators.ADDRESS_INPUT).send_keys(address)

    @allure.step('Выбираем станцию метро: {station}')
    def set_metro(self, station):
        self.click_element(OrderPageLocators.METRO_INPUT)
        self.click_element(OrderPageLocators.metro_station(station))

    @allure.step('Заполняем поле «Телефон»: {phone}')
    def set_phone(self, phone):
        self.find_element(OrderPageLocators.PHONE_INPUT).send_keys(phone)

    @allure.step('Нажимаем кнопку «Далее»')
    def click_next(self):
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step('Заполняем поле «Когда привезти самокат»: {date}')
    def set_date(self, date):
        date_input = self.find_element(OrderPageLocators.DATE_INPUT)
        date_input.send_keys(date)
        date_input.send_keys(Keys.RETURN)

    @allure.step('Выбираем срок аренды: {period}')
    def set_rental_period(self, period):
        self.click_element(OrderPageLocators.RENTAL_PERIOD_DROPDOWN)
        self.click_element(OrderPageLocators.rental_period_option(period))

    @allure.step('Выбираем цвет самоката: {color}')
    def set_color(self, color):
        if color == 'black':
            self.click_element(OrderPageLocators.COLOR_BLACK)
        elif color == 'grey':
            self.click_element(OrderPageLocators.COLOR_GREY)

    @allure.step('Заполняем комментарий: {comment}')
    def set_comment(self, comment):
        if comment:
            self.find_element(OrderPageLocators.COMMENT_INPUT).send_keys(comment)

    @allure.step('Нажимаем кнопку «Заказать» на форме')
    def click_order_button(self):
        self.click_element(OrderPageLocators.ORDER_BUTTON)

    @allure.step('Подтверждаем заказ — нажимаем «Да»')
    def confirm_order(self):
        self.click_element(OrderPageLocators.CONFIRM_YES_BUTTON)

    @allure.step('Получаем текст модального окна после оформления заказа')
    def get_success_modal_text(self):
        return self.get_text(OrderPageLocators.ORDER_SUCCESS_HEADER)

    def fill_order_form_step_one(self, name, surname, address, metro, phone):
        self.set_name(name)
        self.set_surname(surname)
        self.set_address(address)
        self.set_metro(metro)
        self.set_phone(phone)
        self.click_next()

    def fill_order_form_step_two(self, date, rental_period, color, comment):
        self.set_date(date)
        self.set_rental_period(rental_period)
        self.set_color(color)
        self.set_comment(comment)
        self.click_order_button()
        self.confirm_order()
