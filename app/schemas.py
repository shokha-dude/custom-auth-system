from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


# ========== User schemas ==========
class UserBase(BaseModel):
    email: EmailStr
    first_name: str = Field(..., min_length=1, max_length=50)
    last_name: str = Field(..., min_length=1, max_length=50)
    middle_name: Optional[str] = Field(None, max_length=50)


class UserCreate(UserBase):
    password: str =Field(..., min_length=6)
    confirm_password: str = Field(..., min_length=6)

    def __init__(self, **data):
        super().__init__(**data)
        if self.password != self.confirm_password:
            raise ValueError("Password do not match")


class UserUpdate(BaseModel):
    first_name: Optional[str] = Field(None, min_length=1, max_length=50)
    last_name: Optional[str] = Field(None, min_length=1, max_length=50)
    middle_name: Optional[str] = Field(None, min_length=1, max_length=50)
    email: Optional[EmailStr] = None
    password: Optional[str] = Field(None, min_length=6)


class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


# ========== Auth schemas ==========
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    email: EmailStr
    password: str


class LoginRequest(BaseModel):
    email: EmailStr
    password: str
    

# ========== Permission schemas ==========
class PermissionRuleBase(BaseModel):
    role_id: int
    element_id: int
    read_permission: bool = False
    read_all_permission: bool = False
    create_permission: bool = False
    update_permission: bool = False
    update_all_permission: bool = False
    delete_permission: bool = False
    delete_all_permission: bool = False


class PermissionRuleCreate(PermissionRuleBase):
    pass


class PermissionRuleResponse(PermissionRuleBase):
    id: int

    class Config:
        from_attributes = True


# ========== Role schemas ==========
class RoleBase(BaseModel):
    name: str


class RoleCreate(RoleBase):
    pass


class RoleResponse(RoleBase):
    id: int

    class Config:
        from_attribute = True


# ========== Business Element schemas ==========
class BusinessElementBase(BaseModel):
    name: str

class BusinessElementCreate(BusinessElementBase):
    pass

class BusinessElementResponse(BusinessElementBase):
    id: int

    class Config:
        from_attributes = True

# ========== Mock resources schemas ==========
class MockResource(BaseModel):
    id: int
    name: str
    owner_id: int
    created_at: datetime

class MockResourceCreate(BaseModel):
    name: str