import uuid
from sqlalchemy import ForeignKey, Column, String, Integer, Numeric, Boolean, Text, DateTime, Uuid
from sqlalchemy.orm import relationship
from database import base
from datetime import datetime

class CustomUser(base):
    __tablename__ = 'users'
    id = Column(Uuid, primary_key=True, default=uuid.uuid4)
    username = Column(String(50), unique=True, index=True)
    last_name = Column(String(50))
    first_name = Column(String(50))
    email = Column(String(40))
    is_active = Column(Boolean, default=True)
    is_staff = Column(Boolean, default=False)
    password = Column(String(100))

    orders = relationship('Orders', back_populates='user')
    products = relationship('Products', back_populates='owner_user')

class Category(base):
    __tablename__ = 'categories'
    id = Column(Integer, primary_key=True, unique=True)
    name = Column(String(20))
    created_at = Column(DateTime, default=datetime.now)

    products = relationship('Products', back_populates='category')

class Post(base):
    __tablename__ = 'posts'

    id = Column(Integer, primary_key=True, unique=True)
    title = Column(String(40))
    category = Category(String(40))
    desc = Column(String(100))