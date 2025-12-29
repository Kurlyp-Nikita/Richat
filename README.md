# Richat - Django + Stripe Integration

Тестовое задание: интеграция Django с платежной системой Stripe.

## Описание

Простой Django сервер с интеграцией Stripe API для создания платежных форм для товаров.

## Функционал

- ✅ Модель Item (name, description, price)
- ✅ API endpoint `GET /buy/{id}` - получение Stripe Session Id
- ✅ API endpoint `GET /item/{id}` - HTML страница с информацией о товаре и кнопкой Buy
- ✅ Интеграция со Stripe Checkout
- ✅ Django Admin панель
- ✅ Использование environment variables

## Установка и запуск

### 1. Клонирование репозитория

```bash
git clone <your-repo-url>
cd Richat
```

### 2. Создание виртуального окружения

```bash
python -m venv venv
```

### 3. Активация виртуального окружения

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 4. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 5. Настройка переменных окружения

1. Создайте файл `.env` в корне проекта
2. Скопируйте содержимое из `.env.example`
3. Получите Stripe API ключи на https://dashboard.stripe.com/test/apikeys
4. Заполните `.env` файл:

```
SECRET_KEY=your-secret-key-here
STRIPE_PUBLIC_KEY=pk_test_your_public_key_here
STRIPE_SECRET_KEY=sk_test_your_secret_key_here
```

### 6. Применение миграций

```bash
python manage.py migrate
```

### 7. Создание суперпользователя

```bash
python manage.py createsuperuser
```

### 8. Запуск сервера

```bash
python manage.py runserver
```

Сервер будет доступен по адресу: http://127.0.0.1:8000/

## Использование

### Добавление товаров

1. Откройте админ-панель: http://127.0.0.1:8000/admin/
2. Войдите с данными суперпользователя
3. Добавьте товары через интерфейс админки

### Просмотр товара и оплата

1. Откройте страницу товара: http://127.0.0.1:8000/item/{id}/
   Например: http://127.0.0.1:8000/item/1/
2. Нажмите кнопку "Buy"
3. Будет создана Stripe Checkout сессия и произойдет редирект на форму оплаты

### Тестовые карты Stripe

Для тестирования используйте следующие карты:

- **Успешная оплата:** 4242 4242 4242 4242
- **Отклоненная карта:** 4000 0000 0000 0002
- **Требуется 3D Secure:** 4000 0025 0000 3155

Любая дата в будущем, любой CVC, любой почтовый индекс.

## API Endpoints

### GET /buy/{id}

Получение Stripe Session Id для оплаты товара.

**Пример запроса:**
```bash
curl http://localhost:8000/buy/1/
```

**Ответ:**
```json
{
  "sessionId": "cs_test_..."
}
```

### GET /item/{id}

Получение HTML страницы с информацией о товаре.

**Пример запроса:**
```bash
curl http://localhost:8000/item/1/
```

**Ответ:** HTML страница с информацией о товаре и кнопкой Buy.

## Структура проекта

```
Richat/
├── app/
│   ├── models.py          # Модель Item
│   ├── views.py           # API endpoints
│   ├── admin.py           # Настройка админки
│   └── migrations/        # Миграции БД
├── Richat/
│   ├── settings.py        # Настройки Django
│   └── urls.py            # URL маршруты
├── templates/
│   ├── item_detail.html   # Шаблон страницы товара
│   ├── success.html       # Страница успешной оплаты
│   └── cancel.html        # Страница отмены оплаты
├── .env                   # Переменные окружения (не в git)
├── .env.example           # Пример переменных окружения
├── requirements.txt       # Зависимости проекта
└── README.md              # Этот файл
```

## Технологии

- Django 5.2
- Stripe API
- Python 3.11+

## Дополнительные задачи (бонусы)

- [ ] Docker контейнеризация
- [ ] Модель Order для объединения нескольких Item
- [ ] Модели Discount и Tax
- [ ] Мультивалютность
- [ ] Payment Intent вместо Session

## Развертывание

Для развертывания на продакшн сервере:

1. Установите переменные окружения на сервере
2. Используйте production Stripe ключи
3. Настройте `ALLOWED_HOSTS` в settings.py
4. Используйте PostgreSQL вместо SQLite
5. Настройте статические файлы

## Лицензия

Этот проект создан в рамках тестового задания.


