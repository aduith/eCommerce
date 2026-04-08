# BCRYPT

# from passlib.context import CryptContext
# from jose import jwt
# from datetime import datetime, timedelta

# SECRET_KEY = "secret123"
# ALGORITHM = "HS256"

# pwd_context = CryptContext(schemes=["bcrypt"])

# def hash_password(password):
#     return pwd_context.hash(password)

# def verify_password(password, hashed):
#     return pwd_context.verify(password, hashed)

# def create_token(data):
#     data["exp"] = datetime.utcnow() + timedelta(minutes = 30)
#     return jwt.encode(data, SECRET_KEY, algorithm = ALGORITHM)


# ARGON2

from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta

SECRET_KEY = "secret123"
ALGORITHM = "HS256"

pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(password: str, hashed: str) -> bool:
    return pwd_context.verify(password, hashed)

def create_token(data: dict) -> str:
    to_encode = data.copy()
    to_encode["exp"] = datetime.utcnow() + timedelta(days=365)
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
