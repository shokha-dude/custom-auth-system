from fastapi import Depends, Request, HTTPException, status
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import User, AccessRoleRule, BusinessElement


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_current_user(request: Request):
    user = request.state.user
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    return user


def get_admin_user(request: Request, db: Session = Depends(get_db)):
    user = get_current_user(request)
    if user.email != "admin@example.com":
        raise HTTPException(status_code=403, detail="Admin required")
    return user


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