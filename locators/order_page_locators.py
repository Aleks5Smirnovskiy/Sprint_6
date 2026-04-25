from selenium.webdriver.common.by import By


class OrderPageLocators:
    # Форма «Для кого самокат»
    NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Имя']")
    SURNAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Адрес: куда привезти заказ']")
    METRO_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Станция метро']")
    PHONE_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")

    # Форма «Про аренду»
    DATE_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Когда привезти самокат']")
    RENTAL_PERIOD_DROPDOWN = (By.CSS_SELECTOR, '.Dropdown-root')
    COLOR_BLACK = (By.ID, 'black')
    COLOR_GREY = (By.ID, 'grey')
    COMMENT_INPUT = (By.CSS_SELECTOR, "input[placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH, "//div[@class='Order_Buttons__1xGrp']//button[not(contains(@class, 'Button_Inverted'))]")

    # Модальное окно подтверждения
    CONFIRM_MODAL = (By.CSS_SELECTOR, '.Order_Modal__YZ-d3')
    CONFIRM_YES_BUTTON = (By.XPATH, "//div[@class='Order_Modal__YZ-d3']//button[text()='Да']")
    ORDER_SUCCESS_HEADER = (By.CSS_SELECTOR, '.Order_ModalHeader__3FDaJ')

    @staticmethod
    def metro_station(station_name):
        return By.XPATH, f"//div[@class='Order_Text__2broi' and text()='{station_name}']"

    @staticmethod
    def rental_period_option(period):
        return By.XPATH, f"//div[@class='Dropdown-option' and text()='{period}']"
