from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import date, datetime


class Token(BaseModel):
    access_token: str
    token_type: str


class UserCreate(BaseModel):
    email: EmailStr
    mobile: str
    password: str


class UserOut(BaseModel):
    id: int
    email: EmailStr
    mobile: str
    is_verified: bool

    class Config:
        orm_mode = True


class ProfileBase(BaseModel):
    full_name: str
    gender: Optional[str]
    dob: Optional[date]
    age: Optional[int]
    height: Optional[str]
    weight: Optional[str]
    marital_status: Optional[str]
    mother_tongue: Optional[str]
    religion: Optional[str]
    caste: Optional[str]
    sub_caste: Optional[str]
    education: Optional[str]
    occupation: Optional[str]
    annual_income: Optional[str]
    location: Optional[str]
    about_me: Optional[str]


class ProfileCreate(ProfileBase):
    pass


class ProfileOut(ProfileBase):
    id: int
    user_id: int

    class Config:
        orm_mode = True
