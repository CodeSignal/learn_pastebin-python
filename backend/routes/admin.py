from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, text
from ..database import get_db
from ..models.user import User, Role
from ..config import JWT_SECRET_KEY
from jose import jwt

router = APIRouter()

async def verify_admin(authorization: str, db: AsyncSession):
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing authorization header")
    
    token = authorization.split(' ')[1] if authorization.startswith('Bearer ') else authorization
    
    try:
        decoded = jwt.decode(token, JWT_SECRET_KEY, algorithms=['HS256'])
        user_id = decoded['userId']
        
        result = await db.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        
        if not user or user.role != Role.ADMIN:
            raise HTTPException(status_code=403, detail="Access denied")
        
        return user
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")

@router.get("/test")
async def admin_test(request: Request, db: AsyncSession = Depends(get_db)):
    authorization = request.headers.get('authorization')
    await verify_admin(authorization, db)
    return {"message": "Admin test endpoint accessed successfully"}

@router.get("/testOpen")
async def admin_test_open():
    return {"message": "Test endpoint is working!"}

@router.get("/accountInfo")
async def account_info(id: str, db: AsyncSession = Depends(get_db)):
    if not id:
        raise HTTPException(status_code=400, detail="Missing user ID parameter")
    
    try:
        # Deliberately vulnerable SQL query for educational purposes
        query = text(f"SELECT * FROM users WHERE id = {id}")
        result = await db.execute(query)
        rows = result.fetchall()
        return [dict(row._mapping) for row in rows]
    except Exception as error:
        raise HTTPException(status_code=500, detail="Internal server error")