from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..models import User
from ..schemas import UserCreate
from ..security import hash_password
from ..security import verify_password
from ..auth import create_token
from ..schemas import UserLogin

router = APIRouter()

def get_db():
        db = SessionLocal()
        try:
                yield db
        finally:
                db.close()

@router.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
        hashed = hash_password(user.password)

        new_user = User(
                username = user.username,
                password = hashed,
                role = "user"
        )

        db.add(new_user)
        db.commit()

        return {"message": "User created"}

@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):

    db_user = db.query(User).filter(User.username == user.username).first()

    if not db_user:
        raise HTTPException(status_code=401)

    if not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401)

    token = create_token({"user_id": db_user.id})

    return {"access_token": token}