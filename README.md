# Бронирование переговорных

Модульные тесты проверяют успешную бронь, отсутствие комнаты, неверный
интервал и семь вариантов расположения новой брони относительно 10:00–11:00.
Брони с общей границей разрешены. При отказе список броней не меняется.

Интеграционный тест вызывает book_room с настоящими репозиториями и читает
запись из bookings. Фикстура db_session откатывает транзакцию после теста.
Интеграционный тест запускается после применения миграций.

- DATABASE_URL — адрес базы для API внутри Docker, с узлом postgres.
- TEST_DATABASE_URL — адрес той же базы для pytest с компьютера, через localhost.
- POSTGRES_USER, POSTGRES_PASSWORD и POSTGRES_DB — пользователь, пароль и имя базы.

Данные PostgreSQL лежат в именованном томе postgres_data. Команда
docker compose down без флага -v сохраняет том, а при новом запуске
PostgreSQL использует те же данные.

## Запуск и тесты в Docker

После клонирования создайте локальный файл настроек:

```sh
cp .env.example .env
```

Соберите образ, поднимите сервисы и запустите тесты:

```sh
docker compose up --build --wait
docker compose exec -T api python -m pytest -m unit
docker compose exec -T api python -m pytest -m integration
```

Swagger UI доступен по адресу http://localhost:8000/docs.
