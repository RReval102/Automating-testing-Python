"""Объект страницы для главной (лендинговой) страницы Effective Mobile.

Класс инкапсулирует селекторы и действия для навигационных блоков
главной страницы. Использование паттерна Page Object позволяет
сконцентрировать локаторы и логику, специфичную для страницы.
"""

import re
from typing import Pattern

from playwright.sync_api import Page, expect

from .base_page import BasePage


class MainPage(BasePage):
    """Класс, представляющий главную страницу Effective Mobile."""

    # Локаторы для пунктов меню навигации.
    ABOUT_LINK = "text=О нас"
    SERVICES_LINK = "text=Услуги"
    CASES_LINK = "text=Кейсы"
    PROJECTS_LINK = "text=Проекты"
    REVIEWS_LINK = "text=Отзывы"
    CONTACTS_LINK = "text=Контакты"

    def __init__(self, page: Page, base_url: str | None = None) -> None:
        super().__init__(page, base_url)

    def click_navigation(self, locator: str) -> None:
        """Кликнуть по навигационной ссылке, указанной селектором.

        Параметры
        ---------
        locator : str
            Селектор для элемента меню. Метод ждёт, пока элемент
            станет видимым и кликабельным, прежде чем осуществить
            нажатие. Это повышает надёжность тестов.
        """
        nav_element = self.page.locator(locator).first
        expect(nav_element).to_be_visible()
        nav_element.click()

    def click_about(self) -> None:
        """Клик по пункту меню «О нас» (About)."""
        self.click_navigation(self.ABOUT_LINK)

    def click_services(self) -> None:
        """Клик по пункту меню «Услуги» (Services)."""
        self.click_navigation(self.SERVICES_LINK)

    def click_cases_or_projects(self) -> None:
        """Клик по пункту «Кейсы» или «Проекты».

        На сайте используются разные названия для раздела с портфолио –
        «Кейсы» или «Проекты», поэтому метод сначала проверяет наличие
        одного локатора и, если он видим, кликает по нему.
        """
        # Определяем, какой из пунктов присутствует на странице
        if self.page.locator(self.CASES_LINK).first.is_visible(timeout=1000):
            self.click_navigation(self.CASES_LINK)
        else:
            self.click_navigation(self.PROJECTS_LINK)

    def click_reviews(self) -> None:
        """Клик по пункту «Отзывы» (Reviews)."""
        self.click_navigation(self.REVIEWS_LINK)

    def click_contacts(self) -> None:
        """Клик по пункту «Контакты» (Contacts)."""
        self.click_navigation(self.CONTACTS_LINK)

    def assert_section_visible(self, keyword: str) -> None:
        """Убедиться, что раздел, содержащий указанный текст, видим.

        После клика по пункту меню страница прокручивается к нужному
        разделу.

        Параметры
        ---------
        keyword : str
            Ключевое слово или фраза, которые должны присутствовать в
            целевом разделе после перехода.
        """
        locator = self.page.locator(f"text={keyword}")
        expect(locator).to_be_visible()

    def assert_url_contains(self, pattern: Pattern[str]) -> None:
        """Проверить, что текущий URL соответствует регулярному выражению.

        Параметры
        ---------
        pattern : re.Pattern
            Скомпилированное регулярное выражение, которое должен
            удовлетворять адрес после клика.
        """
        current = self.get_current_url()
        assert pattern.search(current), f"URL '{current}' не соответствует шаблону {pattern.pattern}"