from fastapi import Request, HTTPException, status, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import AccessRoleRule, BusinessElement, User

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(request: Request, db: Session = Depends(get_db)):
    user = request.state.user

    print(f"DEBUG: user in request.state = {user}")  # Для отладки

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User account is disabled"
        )

    db_user = db.query(User).filter(User.id == user.id).first()
    if not db_user or not db_user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User account is disabled"
        )

    return db_user

def get_admin_user(current_user: User = Depends(get_current_user)):
    """
    Проверка, что пользователь - администратор
    """
    admin_emails = ["admin@example.com"]

    if current_user.email not in admin_emails:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )
    return current_user

def check_permission(user: User, element_name: str, permission_type: str, obj_owner_id: int = None):
    db = SessionLocal()
    element = db.query(BusinessElement).filter(BusinessElement.name == element_name).first()
    if not element:
        return False
    rule = db.query(AccessRoleRule).filter(
        AccessRoleRule.role_id == user.role_id,
        AccessRoleRule.element_id == element.id
    ).first()
    if not rule:
        return False
    if permission_type in ["create", "read", "update", "delete"]:
        if permission_type == "read":
            return rule.read_permission or (obj_owner_id == user.id and rule.read_all_permission)

    return False