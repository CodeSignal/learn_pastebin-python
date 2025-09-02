from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..database import get_db
from ..models.snippet import Snippet
from ..models.user import User
from ..config import JWT_SECRET_KEY
from jose import jwt
import uuid

router = APIRouter()

async def get_current_user(authorization: str, db: AsyncSession):
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing authorization header")
    
    token = authorization.split(' ')[1] if authorization.startswith('Bearer ') else authorization
    
    try:
        decoded = jwt.decode(token, JWT_SECRET_KEY, algorithms=['HS256'])
        user_id = decoded['userId']
        
        result = await db.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        
        if not user:
            raise HTTPException(status_code=401, detail="User not found")
        
        return user
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")

@router.post("")
async def create_snippet(request: Request, db: AsyncSession = Depends(get_db)):
    authorization = request.headers.get('authorization')
    user = await get_current_user(authorization, db)
    
    data = await request.json()
    snippet = Snippet(
        id=str(uuid.uuid4()),
        title=data['title'],
        content=data['content'],
        language=data['language'],
        userId=user.id
    )
    
    db.add(snippet)
    await db.commit()
    await db.refresh(snippet)
    
    return {
        "id": snippet.id,
        "title": snippet.title,
        "content": snippet.content,
        "language": snippet.language,
        "userId": str(snippet.userId)
    }

@router.get("/{id}")
async def get_snippet(id: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Snippet).where(Snippet.id == id))
    snippet = result.scalar_one_or_none()
    
    if not snippet:
        raise HTTPException(status_code=404, detail="Snippet not found")
    
    return {
        "id": snippet.id,
        "title": snippet.title,
        "content": snippet.content,
        "language": snippet.language,
        "userId": str(snippet.userId)
    }

@router.get("")
async def get_user_snippets(request: Request, db: AsyncSession = Depends(get_db)):
    authorization = request.headers.get('authorization')
    user = await get_current_user(authorization, db)
    
    result = await db.execute(select(Snippet).where(Snippet.userId == user.id))
    snippets = result.scalars().all()
    
    return [
        {
            "id": s.id,
            "title": s.title,
            "language": s.language
        }
        for s in snippets
    ]

@router.delete("/{id}")
async def delete_snippet(id: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Snippet).where(Snippet.id == id))
    snippet = result.scalar_one_or_none()
    
    if not snippet:
        raise HTTPException(status_code=404, detail="Snippet not found")
    
    await db.delete(snippet)
    await db.commit()
    
    return {"message": "Snippet deleted successfully"}