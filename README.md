# Telegram Bot для администратора канала

Бот для отправки сообщений о бронированиях в Telegram-канал.

## Установка и запуск

### Предварительные требования
- Python 3.9+
- Docker (опционально)

### Локальная установка

1. Клонируйте репозиторий:
```bash
git clone <repository-url>
cd burchmulla-booking-bot
```

2. Создайте виртуальное окружение:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate  # Windows
```

3. Установите зависимости:
```bash
pip install -r requirements.txt
```

4. Создайте файл `.env` на основе `.env.example`:
```bash
cp .env.example .env
```

5. Настройте переменные окружения в `.env`:
```env
TELEGRAM_BOT_TOKEN=8315120032:AAFlgySRCvzIfhRCATKSvRMM3LKZjPJKoa8
TELEGRAM_CHANNEL_ID=-1003087663920
ENVIRONMENT=development
LOG_LEVEL=INFO
```

6. Запустите бота:
```bash
python src/main.py
```

### Запуск через Docker

1. Соберите образ:
```bash
docker build -t booking-bot .
```

2. Запустите контейнер:
```bash
docker run --env-file .env booking-bot
```

### Запуск через Docker Compose

```bash
docker-compose up -d
```

## Конфигурация

### Переменные окружения

- `TELEGRAM_BOT_TOKEN` - токен бота Telegram
- `TELEGRAM_CHANNEL_ID` - ID канала для отправки сообщений
- `ENVIRONMENT` - окружение (development/production)
- `LOG_LEVEL` - уровень логирования
- `CHECK_INTERVAL` - интервал проверки новых бронирований (в секундах)

### Режимы работы

- **Development** - тестовый режим с mock-данными
- **Production** - режим с подключением к реальному API

## Структура проекта

```
src/
├── core/           # Ядро приложения
├── services/       # Бизнес-логика и сервисы
├── clients/        # Внешние клиенты (Telegram, API сервера)
├── models/         # Модели данных
├── config/         # Конфигурация
├── utils/          # Вспомогательные утилиты
└── main.py         # Точка входа
```

## Логирование

Логи сохраняются в папку `logs/` с ротацией по размеру и времени.

## Мониторинг

Бот предоставляет health check endpoint для мониторинга состояния.
