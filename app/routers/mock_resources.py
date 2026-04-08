from fastapi import APIRouter, Depends, Request, HTTPException
from app.dependencies import get_current_user, check_permission

router = APIRouter(prefix="/api", tags=["business"])

@router.get("/users")
def get_users(Request: Request, current_user=Depends(get_current_user)):
    if not check_permission(current_user, "user", "read_all"):
        raise HTTPException(403, "Forbidden")
    return [{"id": 1, "name": "Mock User"}]


@router.post("/users")
def create_user(request: Request, current_user=Depends(get_current_user)):
    if not check_permission(current_user, "user", "create"):
        raise HTTPException(403, "Forbidden")
    return {"msg": "User created"}