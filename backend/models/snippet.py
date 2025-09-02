from sqlalchemy import Column, String, Text, Integer, ForeignKey
from sqlalchemy.orm import relationship
import uuid
from ..database import Base

class Snippet(Base):
    __tablename__ = 'snippets'
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    language = Column(String, default='typescript')
    userId = Column(Integer, ForeignKey('users.id'), nullable=False)
    
    author = relationship("User", back_populates="snippets")