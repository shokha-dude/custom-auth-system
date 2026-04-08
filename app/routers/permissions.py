from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import AccessRoleRule, Role, BusinessElement
from app.dependencies import get_admin_user, get_db
from app.schemas import PermissionRuleCreate

router = APIRouter(prefix="/admin/permissions", tags=["admin"])

@router.post("/rules")
def create_rule(rule: PermissionRuleCreate, admin = Depends(get_admin_user), db: Session = Depends(get_db)):
    new_rule = AccessRoleRule(**rule.dict())
    db.add(new_rule)
    db.commit()
    return new_rule


@router.get("/rules")
def list_rules(admin=Depends(get_admin_user), db: Session = Depends(get_db)):
    return db.query(AccessRoleRule).all()