
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone
import hashlib
import secrets
import hmac
import os


# --------------------------------------------------
# 1. FastAPI Application
# --------------------------------------------------

app = FastAPI(
    title="User Management API",
    description="FastAPI User Module with JWT Authentication",
    version="1.0"
)


# --------------------------------------------------
# 2. JWT Configuration
# --------------------------------------------------

SECRET_KEY = os.getenv(
    "JWT_SECRET_KEY",
    "development-only-secret-change-before-production"
)

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

security = HTTPBearer()


# --------------------------------------------------
# 3. In-Memory User Storage (No Database)
# --------------------------------------------------

users = []


# --------------------------------------------------
# 4. Pydantic Models
# --------------------------------------------------

class UserRegister(BaseModel):
    username: str = Field(min_length=3)
    email: str
    password: str = Field(min_length=6)


class UserLogin(BaseModel):
    email: str
    password: str


class UserResponse(BaseModel):
    uid: int
    username: str
    email: str


# --------------------------------------------------
# 5. Password Hashing
# --------------------------------------------------

def hash_password(password: str):

    salt = secrets.token_bytes(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        200000
    )

    return salt.hex() + "$" + password_hash.hex()


def verify_password(password: str, stored_password: str):

    salt_hex, original_hash = stored_password.split("$")

    salt = bytes.fromhex(salt_hex)

    new_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        200000
    ).hex()

    return hmac.compare_digest(new_hash, original_hash)


# --------------------------------------------------
# 6. Generate JWT Access Token
# --------------------------------------------------

def create_access_token(user_id: int):

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload = {
        "sub": str(user_id),
        "exp": expire
    }

    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token


# --------------------------------------------------
# 7. JWT Authentication
# --------------------------------------------------

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):

    token = credentials.credentials

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user_id = int(payload.get("sub"))

    except (JWTError, ValueError, TypeError):
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    for user in users:

        if user["uid"] == user_id:
            return user

    raise HTTPException(
        status_code=401,
        detail="User not found"
    )


# ==================================================
# API 1: USER REGISTRATION
# ==================================================
# URL: POST /users/register
# Access: Public
# Required Fields: username, email, password
# ==================================================

@app.post("/users/register", response_model=UserResponse)
def register_user(user: UserRegister):

    # Check whether email already exists

    for u in users:

        if u["email"].lower() == user.email.lower():

            raise HTTPException(
                status_code=409,
                detail="Email already registered"
            )

    # Generate new user ID

    uid = len(users) + 1

    # Create user dictionary

    new_user = {
        "uid": uid,
        "username": user.username,
        "email": user.email,
        "password": hash_password(user.password)
    }

    # Store user in list

    users.append(new_user)

    return {
        "uid": new_user["uid"],
        "username": new_user["username"],
        "email": new_user["email"]
    }


# ==================================================
# API 2: USER LOGIN
# ==================================================
# URL: POST /users/login
# Access: Public
# Required Fields: email, password
# Response: JWT Access Token
# ==================================================

@app.post("/users/login")
def login_user(user: UserLogin):

    # Find user by email

    for u in users:

        if u["email"].lower() == user.email.lower():

            # Verify password

            if verify_password(
                user.password,
                u["password"]
            ):

                # Generate JWT token

                access_token = create_access_token(
                    u["uid"]
                )

                return {
                    "message": "Login successful",
                    "access_token": access_token,
                    "token_type": "bearer"
                }

            break

    raise HTTPException(
        status_code=401,
        detail="Invalid email or password"
    )


# ==================================================
# API 3: GET USER PROFILE
# ==================================================
# URL: GET /users/profile
# Access: Private (JWT Required)
# Required Fields: Bearer Token
# ==================================================

@app.get("/users/profile", response_model=UserResponse)
def get_user_profile(
    current_user: dict = Depends(get_current_user)
):

    return {
        "uid": current_user["uid"],
        "username": current_user["username"],
        "email": current_user["email"]
    }


# --------------------------------------------------
# 8. Home API
# --------------------------------------------------

@app.get("/")
def home():

    return {
        "message": "Welcome to FastAPI User Management API"
    }
