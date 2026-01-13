from datetime import datetime

from zoneinfo import ZoneInfo

from pwdlib import PasswordHash


SECRETY_KEY = 'your-secrety-key' #Provisório
ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRE_MINUTES=30

pwd_context  = PasswordHash.recommended()

def get_password_hash(password: str):
    return pwd_context.hash(password)

def verify_password(plain_password: str, password_hash: str):
    return pwd_context.verify(plain_password, password_hash)

def create_access_token(data: dict):
    to_encode = data.copy()
    
    