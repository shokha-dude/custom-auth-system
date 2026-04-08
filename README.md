# Custom Authentication System

Собственная система аутентификации и авторизации с нуля.

## Архитектура
- RBAC (Role-Based Access Control)
- Собственная система прав доступа
- Сессионная аутентификация
- Мягкое удаление аккаунтов

## Схема прав доступа
- **Role** — роль пользователя (admin, manager, user)
- **BusinessElement** — ресурс (users, products, orders)
- **AccessRoleRule** — правила доступа роли к ресурсу:
  - read_permission — читать свои объекты
  - read_all_permission — читать все объекты
  - create_permission
  - update_permission / update_all_permission
  - delete_permission / delete_all_permission

## Технологии
- Python 3.11+
- FastAPI
- PostgreSQL
- SQLAlchemy

## Установка
```bash
# Создание виртуального окружения
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate  # Windows

# Установка зависимостей
pip install -r requirements.txt

# Настройка переменных окружения
cp .env.example .env
# Отредактируйте .env файл

# Запуск приложения
uvicorn app.main:app --reload