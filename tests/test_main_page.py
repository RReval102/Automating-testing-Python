"""Автоматизированные UI‑тесты для главной страницы Effective Mobile.

Тесты используют паттерн Page Object для взаимодействия с сайтом с
помощью Playwright. Каждый тест открывает главную страницу, кликает
по соответствующему пункту меню в шапке и проверяет, что браузер
перешёл к нужному разделу: в URL появился якорь (`#`), а в
отображаемом разделе присутствует характерный текст.

Чтобы запустить тесты локально, убедитесь, что установлены браузеры
Playwright (``playwright install``) и выполните ``pytest`` в корне
проекта. При запуске внутри Docker прилагаемый ``Dockerfile``
автоматически устанавливает браузеры и запускает тесты.
"""

import re

import pytest
from playwright.sync_api import Page

from pages.main_page import MainPage


@pytest.fixture(scope="session")
def base_url(pytestconfig: pytest.Config) -> str:
    """Прочитать базовый URL из конфигурации pytest.

    Параметр ``base_url`` может быть задан в ``pytest.ini`` или
    переопределён через командную строку.
    """
    return pytestconfig.getini("base_url")


def test_navigation_about(page: Page, base_url: str) -> None:
    """Проверяем, что клик по ссылке «О нас» приводит к разделу «О нас».

    После навигации ожидаем, что в URL будет символ «#» (якорь), а
    текст «Наша цель» присутствует на экране.
    """
    main = MainPage(page, base_url)
    main.goto()
    main.click_about()
    main.assert_url_contains(re.compile(r"#"))
    main.assert_section_visible("Наша цель")


def test_navigation_services(page: Page, base_url: str) -> None:
    """Проверяем, что клик по ссылке «Услуги» приводит к разделу «Услуги».

    Раздел должен содержать фразу «мобильных приложений», описывающую
    услуги по разработке.
    """
    main = MainPage(page, base_url)
    main.goto()
    main.click_services()
    main.assert_url_contains(re.compile(r"#"))
    main.assert_section_visible("мобильных приложений")


def test_navigation_cases_or_projects(page: Page, base_url: str) -> None:
    """Проверяем переход по ссылке «Кейсы» или «Проекты».

    В зависимости от версии сайта пункт может называться по‑разному.
    Ожидаем, что откроется раздел с заголовком «ЦЕЛЬ ПРОЕКТА».
    """
    main = MainPage(page, base_url)
    main.goto()
    main.click_cases_or_projects()
    main.assert_url_contains(re.compile(r"#"))
    # Раздел портфолио обычно содержит заголовок «ЦЕЛЬ ПРОЕКТА»
    main.assert_section_visible("ЦЕЛЬ ПРОЕКТА")


def test_navigation_reviews(page: Page, base_url: str) -> None:
    """Проверяем переход по ссылке «Отзывы».

    После клика должно отображаться содержимое раздела с отзывами,
    включающее заголовок «ОТЗЫВЫ КЛИЕНТОВ».
    """
    main = MainPage(page, base_url)
    main.goto()
    main.click_reviews()
    main.assert_url_contains(re.compile(r"#"))
    # В разделе отзывов должен быть заголовок «ОТЗЫВЫ КЛИЕНТОВ»
    main.assert_section_visible("ОТЗЫВЫ КЛИЕНТОВ")


def test_navigation_contacts(page: Page, base_url: str) -> None:
    """Проверяем переход по ссылке «Контакты».

    Раздел должен содержать фразу «Остались вопросы», приглашая
    пользователя оставить заявку на консультацию.
    """
    main = MainPage(page, base_url)
    main.goto()
    main.click_contacts()
    main.assert_url_contains(re.compile(r"#"))
    # Раздел «Контакты» обычно содержит фразу «Остались вопросы»
    main.assert_section_visible("Остались вопросы")