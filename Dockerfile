# Використовуємо легкий Python образ
FROM python:3.11-slim

# Робоча директорія всередині контейнера
WORKDIR /app

# Копіюємо тести у контейнер
COPY tests_lesson29/ ./tests_lesson29

# Встановлюємо залежності
RUN pip install --no-cache-dir psycopg2-binary pytest

# Команда за замовчуванням: запуск pytest
CMD ["pytest", "tests_lesson29"]