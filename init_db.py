#!/usr/bin/env python3
"""
Скрипт для инициализации базы данных тестовыми данными
"""

from app.database import engine, SessionLocal
from app.models import Base, User, Role, BusinessElement, AccessRoleRule
from app.auth import get_password_hash
import os

def init_database():
    """Создает таблицы и заполняет их тестовыми данными"""

    # Удаляем старый файл БД
    if os.path.exists("auth_app.db"):
        os.remove("auth_app.db")
        print("🗑️  Removed old database file")

    # 1. Создаем все таблицы
    print("📦 Creating tables...")
    Base.metadata.create_all(bind=engine)
    print("✅ Tables created")

    db = SessionLocal()

    try:
        # 2. Добавляем роли
        print("👥 Adding roles...")
        roles = [
            Role(name="admin"),
            Role(name="manager"),
            Role(name="user"),
            Role(name="guest")
        ]
        for role in roles:
            db.add(role)
        db.commit()
        print(f"✅ Added {len(roles)} roles")

        # 3. Добавляем бизнес-объекты (ресурсы)
        print("📚 Adding business elements...")
        elements = [
            BusinessElement(name="users"),
            BusinessElement(name="products"),
            BusinessElement(name="orders"),
            BusinessElement(name="permissions")
        ]
        for element in elements:
            db.add(element)
        db.commit()
        print(f"✅ Added {len(elements)} business elements")

        # 4. Добавляем пользователей
        print("👤 Adding users...")
        users_data = [
            ("admin@example.com", "Admin", "System", None, "admin123", True),
            ("manager@example.com", "John", "Manager", "M.", "manager123", True),
            ("user@example.com", "Simple", "User", None, "user123", True),
            ("inactive@example.com", "Inactive", "User", None, "inactive123", False),
        ]

        for email, first_name, last_name, middle_name, password, is_active in users_data:
            user = User(
                email=email,
                first_name=first_name,
                last_name=last_name,
                middle_name=middle_name,
                hashed_password=get_password_hash(password),
                is_active=is_active
            )
            db.add(user)

        db.commit()
        print(f"✅ Added {len(users_data)} users")

        # Получаем ID ролей и элементов
        admin_role = db.query(Role).filter(Role.name == "admin").first()
        manager_role = db.query(Role).filter(Role.name == "manager").first()
        user_role = db.query(Role).filter(Role.name == "user").first()
        guest_role = db.query(Role).filter(Role.name == "guest").first()

        users_element = db.query(BusinessElement).filter(BusinessElement.name == "users").first()
        products_element = db.query(BusinessElement).filter(BusinessElement.name == "products").first()
        orders_element = db.query(BusinessElement).filter(BusinessElement.name == "orders").first()
        permissions_element = db.query(BusinessElement).filter(BusinessElement.name == "permissions").first()

        # 5. Добавляем правила доступа
        print("🔐 Adding permission rules...")

        rules = [
            # Admin имеет полный доступ ко всему
            AccessRoleRule(
                role_id=admin_role.id,
                element_id=users_element.id,
                read_permission=True,
                read_all_permission=True,
                create_permission=True,
                update_permission=True,
                update_all_permission=True,
                delete_permission=True,
                delete_all_permission=True
            ),
            AccessRoleRule(
                role_id=admin_role.id,
                element_id=products_element.id,
                read_permission=True,
                read_all_permission=True,
                create_permission=True,
                update_permission=True,
                update_all_permission=True,
                delete_permission=True,
                delete_all_permission=True
            ),
            AccessRoleRule(
                role_id=admin_role.id,
                element_id=orders_element.id,
                read_permission=True,
                read_all_permission=True,
                create_permission=True,
                update_permission=True,
                update_all_permission=True,
                delete_permission=True,
                delete_all_permission=True
            ),
            AccessRoleRule(
                role_id=admin_role.id,
                element_id=permissions_element.id,
                read_permission=True,
                read_all_permission=True,
                create_permission=True,
                update_permission=True,
                update_all_permission=True,
                delete_permission=True,
                delete_all_permission=True
            ),

            # Manager может читать всех пользователей, но редактировать только своих
            AccessRoleRule(
                role_id=manager_role.id,
                element_id=users_element.id,
                read_permission=True,
                read_all_permission=True,
                create_permission=False,
                update_permission=True,
                update_all_permission=False,
                delete_permission=False,
                delete_all_permission=False
            ),

            # Обычный пользователь может только читать и редактировать себя
            AccessRoleRule(
                role_id=user_role.id,
                element_id=users_element.id,
                read_permission=True,
                read_all_permission=False,
                create_permission=False,
                update_permission=True,
                update_all_permission=False,
                delete_permission=True,
                delete_all_permission=False
            ),

            # Гость может только читать товары
            AccessRoleRule(
                role_id=guest_role.id,
                element_id=products_element.id,
                read_permission=True,
                read_all_permission=True,
                create_permission=False,
                update_permission=False,
                update_all_permission=False,
                delete_permission=False,
                delete_all_permission=False
            ),
        ]

        for rule in rules:
            db.add(rule)
        db.commit()
        print(f"✅ Added {len(rules)} permission rules")

        # 6. Выводим информацию для тестирования
        print("\n" + "="*50)
        print("🎉 DATABASE INITIALIZED SUCCESSFULLY!")
        print("="*50)
        print("\n📋 Test credentials:")
        print("-" * 30)
        print("Admin:     admin@example.com / admin123")
        print("Manager:   manager@example.com / manager123")
        print("User:      user@example.com / user123")
        print("Inactive:  inactive@example.com / inactive123 (blocked)")
        print("-" * 30)

        print("\n🔑 Permission rules created:")
        print("-" * 50)
        print("Admin:     FULL ACCESS to everything")
        print("Manager:   READ all users, UPDATE only self")
        print("User:      READ/UPDATE only self")
        print("Guest:     READ only products")
        print("-" * 50)

    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    print("🚀 Starting database initialization...\n")
    init_database()