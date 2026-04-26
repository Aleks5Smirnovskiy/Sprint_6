import allure
import pytest

from pages.main_page import MainPage
from data import FAQ_QUESTIONS_AND_ANSWERS


class TestFaqDropdown:

    @allure.title('Проверка выпадающего списка FAQ: вопрос #{index}')
    @allure.description('При клике на вопрос открывается соответствующий текст ответа')
    @pytest.mark.parametrize(
        'index, question, expected_answer',
        FAQ_QUESTIONS_AND_ANSWERS,
        ids=[q[1][:40] for q in FAQ_QUESTIONS_AND_ANSWERS]
    )
    def test_faq_dropdown(self, driver, index, question, expected_answer):
        main_page = MainPage(driver)
        main_page.open()
        main_page.accept_cookies()
        main_page.click_faq_question(index)
        actual_answer = main_page.get_faq_answer_text(index)
        assert actual_answer == expected_answer, (
            f'Ответ на вопрос "{question}" не совпадает. '
            f'Ожидали: "{expected_answer}", получили: "{actual_answer}"'
        )
