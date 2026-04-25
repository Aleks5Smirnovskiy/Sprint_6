# Sprint_6

Автотесты для учебного сервиса «Яндекс.Самокат» (https://qa-scooter.education-services.ru/).

## Структура проекта

- `pages/` — Page Object классы (BasePage, MainPage, OrderPage)
- `locators/` — локаторы для каждой страницы
- `tests/` — тесты
  - `test_faq.py` — тесты выпадающего списка «Вопросы о важном»
  - `test_order.py` — тесты заказа самоката, перехода по логотипам
- `data.py` — тестовые данные
- `conftest.py` — фикстуры (запуск Firefox)
- `allure_results/` — результаты Allure

## Запуск тестов

```bash
pip install -r requirements.txt
pytest tests/ --alluredir=allure_results -v
```

## Allure-отчёт

```bash
allure serve allure_results
```
