# Используйте официальную среду выполнения Python в качестве родительского образа
FROM python:3.10-slim

# Установите рабочий каталог внутри контейнера
WORKDIR /app

# Сначала скопируйте файл зависимостей, чтобы использовать кэш Docker
COPY requirements.txt ./

# Установите зависимости Python и браузеры Playwright
RUN pip install --no-cache-dir -r requirements.txt \
    && python -m playwright install --with-deps

# Скопируйте остальные файлы проекта в контейнер
COPY . .

# Установите команду по умолчанию для запуска тестов с помощью pytest
# По умолчанию результаты Allure сохраняются в папке `allure-results`
CMD ["pytest", "--alluredir=allure-results"]