from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.schemas import (
    UserCreate, 
    UserLogin, 
    Token,
    ForgotPasswordRequest, 
    ResetPasswordRequest
)
from app.services.auth_service import (
    signup_user,
    authenticate_user,
    create_password_reset,
    reset_user_password,
)   

router = APIRouter()

@router.post("/signup", status_code=201)
def signup(user: UserCreate, db: Session = Depends(get_db)):
    created_user = signup_user(
        db,
        email=user.email,
        password=user.password,
        first_name=user.first_name,
        last_name=user.last_name,
    )
    
    if not created_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    return {"message": "User created successfully"}


@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    token = authenticate_user(db, email=user.email, password=user.password)
    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    return {"access_token": token, "token_type": "bearer"}

@router.post("/forgot-password")
def forgot_password(data: ForgotPasswordRequest, db: Session = Depends(get_db)):
    token = create_password_reset(db, email=data.email)

    return {
        "message": "If the email exists, a reset link will be sent",
        "reset_token": token,  # later replaced with email
    }

@router.post("/reset-password")
def reset_password(data: ResetPasswordRequest, db: Session = Depends(get_db)):
    success = reset_user_password(
        db,
        token=data.token,
        new_password=data.new_password,
    )

    if not success:
        raise HTTPException(status_code=400, detail="Invalid or expired token")

    return {"message": "Password reset successful"}


@router.get("/me")
def read_current_user(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "first_name": current_user.first_name,
        'last_name': current_user.last_name
    }
