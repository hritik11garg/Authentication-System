from datetime import datetime

from sqlalchemy.orm import Session

from app.models.user import User
from app.models.password_reset import PasswordResetToken
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    generate_reset_token,
    hash_token,
    reset_token_expiry,
)

def signup_user(db: Session, *, email: str, password: str, first_name: str, last_name: str):
    existing_user = db.query(User).filter(User.email == email).first()
    if existing_user:
        return None
    
    user = User(
        email=email,
        password_hash=hash_password(password),
        first_name=first_name,
        last_name=last_name,
    )

    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def authenticate_user(db: Session, *, email: str, password: str):
    user = db.query(User).filter(User.email == email).first()
    if not user:
        return None

    if not verify_password(password, user.password_hash):
        return None

    token = create_access_token({"sub": user.email})
    return token


def create_password_reset(db: Session, *, email: str):
    user = db.query(User).filter(User.email == email).first()
    if not user:
        return None

    raw_token = generate_reset_token()

    reset_entry = PasswordResetToken(
        user_id=user.id,
        token_hash=hash_token(raw_token),
        expires_at=reset_token_expiry(),
        used=False,
    )

    db.add(reset_entry)
    db.commit()
    return raw_token

def reset_user_password(db: Session, *, token: str, new_password: str):
    token_hash = hash_token(token)

    reset_token = db.query(PasswordResetToken).filter(
        PasswordResetToken.token_hash == token_hash,
        PasswordResetToken.used == False,
        PasswordResetToken.expires_at > datetime.utcnow(),
    ).first()

    if not reset_token:
        return False

    user = db.query(User).filter(User.id == reset_token.user_id).first()
    if not user:
        return False

    user.password_hash = hash_password(new_password)
    reset_token.used = True

    db.commit()
    return True
