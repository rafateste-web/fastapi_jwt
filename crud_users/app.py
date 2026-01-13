from fastapi import FastAPI, Depends

from fastapi.exceptions import HTTPException

from fastapi.security import OAuth2PasswordRequestForm

from http import HTTPStatus

from sqlalchemy import select
from sqlalchemy.orm import Session

from security import get_password_hash, verify_password

from database import get_session
from models import User
from schemas import UserSchema, UserPublic, Token



app = FastAPI()


@app.get('/user/{id}', status_code=HTTPStatus.OK, response_model=UserPublic)
def get_user(id: int, session : Session = Depends(get_session)):
    db_user = session.scalar(
        select(User).where(User.id == id)
    )
    
    if not db_user:
        raise HTTPException(status_code=HTTPStatus.NOT_FOUND, detail='User not Found!')
    
    
    return db_user

@app.post('/users/', status_code=HTTPStatus.CREATED, response_model=UserPublic)
def post_users(user:UserSchema, session : Session = Depends(get_session)):
    
    db_user = session.scalar(
        select(User).where(User.email == user.email or User.username == user.username)
    )
    
    if db_user:
        if db_user.username == user.username:
            message_error = 'Username already exists!'
        else:
            message_error = 'Email already exists!'
        
        raise HTTPException(
            status_code=HTTPStatus.CONFLICT,
            detail=message_error
        )
        
    db_user = User(
        id=None,
        username=user.username,
        email=user.email,
        password=get_password_hash(user.password),
        created_at=None
    )
    
    session.add(db_user)
    session.commit()
    
    session.refresh(db_user)
    
    return db_user

@app.put('/user/{id}', status_code=HTTPStatus.OK, response_model=UserPublic)
def put_user(id: int, user:UserSchema, session : Session = Depends(get_session)):
    
    db_user = session.scalar(
        select(User).where(User.id == id)
    )
    
    if not db_user:
        
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail="User not Found!"
        )
    
    
    db_user = User(
        id=None,
        username=user.username,
        email=user.email,
        password=get_password_hash(user.password),
        created_at=None
    )

    session.commit()
    session.refresh(db_user)
    
    
    return db_user

@app.delete('/user/{id}', status_code=HTTPStatus.OK, response_model=UserPublic)
def delete_user(id: int, session : Session = Depends(get_session)):
    
    db_user = session.scalar(
        select(User).where(User.id == id)
    )
    
    if not db_user:
        
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND,
            detail="User not Found!"
        )
    
    
    session.delete(db_user)
    session.commit()
    
    
    return db_user


@app.post('/token', response_model=Token)
def login_create_token(
    form_data : OAuth2PasswordRequestForm = Depends(),
    session: Session = Depends(get_session)
):
    
    user = session.scalar(select(User).where(User.email == form_data.username))
    
    if not user:
        raise HTTPException(
            status_code=HTTPStatus.UNAUTHORIZED,
            detail='Incorrect email or password!'
        )
    
    if not verify_password(form_data.password, user.password):
        raise HTTPException(
            status_code=HTTPStatus.UNAUTHORIZED,
            detail='Incorrect email or password! '
        )
    
    