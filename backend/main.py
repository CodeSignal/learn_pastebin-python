from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from .database import create_tables, get_engine
from .models.user import User, Role
from .database import async_session
from .routes import auth, snippets, admin
import bcrypt
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files from the frontend/dist directory
if os.path.exists("frontend/dist"):
    app.mount("/assets", StaticFiles(directory="frontend/dist/assets"), name="assets")

@app.on_event("startup")
async def startup_event():
    engine = get_engine()
    await create_tables(engine)
    
    # Create default test user
    async with async_session() as session:
        from sqlalchemy import select
        result = await session.execute(select(User).where(User.username == 'admin'))
        existing_user = result.scalar_one_or_none()
        
        if not existing_user:
            hashed_password = bcrypt.hashpw(b'codesignal', bcrypt.gensalt()).decode('utf-8')
            test_user = User(username='admin', password=hashed_password, role=Role.ADMIN)
            session.add(test_user)
            await session.commit()

# Include routers
app.include_router(auth.router, prefix="/api/auth")
app.include_router(snippets.router, prefix="/api/snippets")
app.include_router(admin.router, prefix="/api/admin")

# Catch-all route to serve React app
@app.get("/{full_path:path}")
async def serve_react_app(full_path: str):
    if full_path.startswith("api/"):
        from fastapi import HTTPException
        raise HTTPException(status_code=404)
    
    # Serve index.html for client-side routing
    if os.path.exists("frontend/dist/index.html"):
        return FileResponse("frontend/dist/index.html")
    else:
        from fastapi import HTTPException
        raise HTTPException(status_code=404)