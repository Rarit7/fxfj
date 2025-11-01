"""产品数据模型"""
from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean
from datetime import datetime
from app.database import Base


class Product(Base):
    """药品/商品模型"""
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    product_name = Column(String(255), index=True)
    brand_name = Column(String(255), nullable=True)
    registration_number = Column(String(100), nullable=True)
    components = Column(Text, nullable=True)  # JSON存储成分列表
    contains_prohibited = Column(Boolean, default=False)
    prohibited_substances = Column(Text, nullable=True)  # JSON存储
    risk_level = Column(String(50), nullable=True)  # 低、中、高
    source_platform = Column(String(100), nullable=True)  # 淘宝、小红书等
    source_url = Column(String(500), nullable=True)
    market_status = Column(String(100), nullable=True)  # 在售、下架等
    detected_date = Column(DateTime, nullable=True)
    evidence = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    class Config:
        from_attributes = True
