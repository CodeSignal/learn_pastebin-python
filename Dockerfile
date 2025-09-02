# Use Python as base image
FROM python:3.11-slim

# Install system dependencies for database
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements
COPY requirements.txt ./

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Build the frontend
WORKDIR /app/frontend
RUN npm install
RUN npm run build

WORKDIR /app

# Copy built frontend
RUN mkdir -p static && cp -r frontend/dist/* static/

# Initialize database
RUN python -c "
import asyncio
from backend.database import create_tables, get_engine
from backend.models.user import User
from sqlalchemy.ext.asyncio import AsyncSession
import bcrypt

async def init():
    engine = get_engine()
    await create_tables(engine)
    async with AsyncSession(engine) as session:
        admin = User(username='admin', password=bcrypt.hashpw(b'admin', bcrypt.gensalt()).decode(), role='admin')
        session.add(admin)
        await session.commit()

asyncio.run(init())
"

# Expose port
EXPOSE 8000

# Start the server
CMD ["python", "main.py"]