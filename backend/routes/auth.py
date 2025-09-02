from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..database import get_db
from ..models.user import User, Role
from ..config import JWT_SECRET_KEY
import bcrypt
from jose import jwt

router = APIRouter()

@router.post("/register")
async def register(request: Request, db: AsyncSession = Depends(get_db)):
    data = await request.json()
    username = data.get('username')
    password = data.get('password')
    role = data.get('role', 'user')
    
    # Ensure role is either 'admin' or 'user'
    user_role = Role.ADMIN if role == 'admin' else Role.USER
    
    result = await db.execute(select(User).where(User.username == username))
    existing_user = result.scalar_one_or_none()
    
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already exists")
    
    hashed_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode('utf-8')
    user = User(username=username, password=hashed_password, role=user_role)
    
    db.add(user)
    await db.commit()
    await db.refresh(user)
    
    return {"message": "User registered successfully", "userId": user.id}

@router.post("/login")
async def login(request: Request, db: AsyncSession = Depends(get_db)):
    data = await request.json()
    username = data.get('username')
    password = data.get('password')
    
    result = await db.execute(select(User).where(User.username == username))
    user = result.scalar_one_or_none()
    
    if user and bcrypt.checkpw(password.encode(), user.password.encode()):
        token = jwt.encode({'userId': user.id}, JWT_SECRET_KEY, algorithm='HS256')
        return {"token": token}
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")