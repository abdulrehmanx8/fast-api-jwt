from fastapi import FastAPI
from fastapi import HTTPException, Depends, status
from . import models
from . import schemas
from .database import engine, get_db
from sqlalchemy.orm import Session
from . import utils

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/sqlalchemy")
def test_post(db: Session = Depends(get_db)):
    return {"status": "success"}

@app.post("/register", response_model=schemas.Userout)
def reg_user(body: schemas.Userlogin, db: Session = Depends(get_db)):
    existing_user = db.query(models.User).filter(models.User.email == body.email).first()
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")

    hashed = utils.hash_password(body.password)
    body.password = hashed
    new_user = models.User(**body.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@app.post("/login")
def login(body: schemas.Userlogin, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == body.email).first()
    if not user or not utils.verify_password(body.password, user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    token = utils.create_access_token({"user_id": user.id, "email": user.email})
    return {"access_token": token, "token_type": "bearer"}


@app.get("/authorization")
def is_auth(current_user: models.User = Depends(utils.get_current_user)):
    return {"user_id": current_user.id, "email": current_user.email}