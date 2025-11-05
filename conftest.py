"""Глобальная конфигурация pytest и фикстуры.

Этот файл содержит общие фикстуры для набора тестов, например
настройку фикстуры ``page`` Playwright с разумными тайм‑аутами и
предоставление базового URL из ``pytest.ini``. При необходимости сюда
можно добавлять дополнительные фикстуры. Комментарии оставлены на
русском языке для удобства.
"""

import os
import pytest
from playwright.sync_api import Browser, BrowserContext, Page, Playwright


@pytest.fixture(scope="session")
def base_url(pytestconfig: pytest.Config) -> str:
    """Вернуть базовый URL из конфигурации pytest.

    Если установлена переменная окружения ``BASE_URL``, она имеет
    приоритет над значением из ``pytest.ini``. Такая гибкость полезна
    при запуске тестов в CI, где проще передать URL через переменные
    среды, чем через аргументы командной строки.
    """
    env_url = os.environ.get("BASE_URL")
    if env_url:
        return env_url
    return pytestconfig.getini("base_url")


@pytest.fixture(scope="session")
def browser(playwright: Playwright) -> Browser:
    """Переопределить стандартную фикстуру браузера и запустить Chromium в безголовом режиме.

    При необходимости здесь можно добавить аргументы командной строки
    для браузера или поменять тип браузера. 
    """
    browser = playwright.chromium.launch(headless=True)
    yield browser
    browser.close()


@pytest.fixture(scope="session")
def context(browser: Browser) -> BrowserContext:
    """Создать единый контекст браузера на всю сессию.

    Использование контекста на уровне сессии ускоряет выполнение
    тестов за счёт повторного использования cookies и других данных.
    """
    context = browser.new_context()
    yield context
    context.close()


@pytest.fixture(scope="function")
def page(context: BrowserContext) -> Page:
    """Предоставить новую страницу для каждой тестовой функции.

    После завершения теста страница закрывается. Здесь также
    увеличивается стандартный тайм‑аут, чтобы терпимее относиться к
    возможным задержкам в сети.
    """
    page = context.new_page()
    # Увеличиваем тайм‑аут по умолчанию для потенциально медленного интернета
    page.set_default_timeout(20_000)
    yield page
    page.close()