"""Базовый объект страницы, предоставляющий общие функции для всех страниц.

Этот класс инкапсулирует объект Playwright ``Page`` и опциональный
``base_url`` так, чтобы все классы страниц могли наследовать общие
поведения, такие как переход на корневой URL.
"""

from typing import Optional

from playwright.sync_api import Page


class BasePage:
    """Базовый класс для всех объектов страниц.

    Параметры
    ---------
    page : Page
        Экземпляр страницы Playwright, с которым будут выполняться
        действия. Предоставляется фикстурой ``pytest-playwright``.
    base_url : str, необязательный
        Корневой адрес тестируемого приложения. По умолчанию
        используется сайт компании. Это позволяет переопределять URL
        через конфигурацию без изменения кода.
    """

    def __init__(self, page: Page, base_url: Optional[str] = None) -> None:
        # Сохраняем объект страницы. Он используется для всех действий
        self.page = page
        # Базовый URL по умолчанию может быть переопределён через pytest.ini
        # или передан явно. Это удобно для запуска тестов на разных
        # окружениях (продакшн, стейдж, локально).
        self.base_url = base_url or "https://effective-mobile.ru/"

    def goto(self, url: Optional[str] = None) -> None:
        """Перейти по указанному URL или по базовому URL.

        Если URL не передан, используется ``base_url``. 
        """
        target = url or self.base_url
        # Ждём завершения сетевой активности для большей стабильности
        self.page.goto(target, wait_until="networkidle")

    def get_current_url(self) -> str:
        """Вернуть текущий URL страницы."""
        return self.page.url