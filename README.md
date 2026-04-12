echo "# Custom Auth System

## Описание
Система аутентификации и авторизации на FastAPI с JWT токенами и ролевой моделью доступа.

## Технологии
- FastAPI
- SQLAlchemy
- SQLite/PostgreSQL
- JWT (python-jose)
- SHA256 для паролей (для тестирования)

## Установка и запуск

\`\`\`bash
# Клонирование репозитория
git clone https://github.com/ваш-username/custom-auth-system.git
cd custom-auth-system

# Создание виртуального окружения
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\\Scripts\\activate  # Windows

# Установка зависимостей
pip install -r requirements.txt

# Инициализация базы данных
python init_db.py

# Запуск сервера
python run.py
\`\`\`

## Тестовые учетные записи

| Роль | Email | Пароль |
|------|-------|--------|
| Admin | admin@example.com | admin123 |
| Manager | manager@example.com | manager123 |
| User | user@example.com | user123 |
| Inactive | inactive@example.com | inactive123 |

## API Эндпоинты

### Аутентификация
- \`POST /auth/register\` - регистрация
- \`POST /auth/login\` - вход (JWT)
- \`POST /auth/logout\` - выход

### Пользователи
- \`GET /users/me\` - свой профиль
- \`PUT /users/me\` - обновление профиля
- \`DELETE /users/me\` - удаление аккаунта
- \`GET /users/\` - все пользователи (admin only)

## Права доступа

- **Admin**: полный доступ ко всем ресурсам
- **Manager**: чтение всех пользователей, обновление только себя
- **User**: только свои данные
- **Guest**: только чтение товаров

## Документация API

После запуска сервера: http://localhost:8000/docs

## Лицензия

MIT
" > README.md