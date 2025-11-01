"""物质数据模型"""
from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class Substance(Base):
    """禁用物质模型"""
    __tablename__ = "substances"

    id = Column(Integer, primary_key=True, index=True)
    english_name = Column(String(255), unique=True, index=True)
    chinese_name = Column(String(255), index=True)
    cas_number = Column(String(50), unique=True, nullable=True)
    molecular_formula = Column(String(100), nullable=True)
    molecular_weight = Column(String(50), nullable=True)
    category = Column(String(100), index=True)  # 蛋白同化制剂、肽类激素等
    wada_list_entry = Column(String(50), nullable=True)
    detection_window = Column(String(100), nullable=True)
    main_metabolites = Column(Text, nullable=True)
    detection_methods = Column(Text, nullable=True)  # JSON存储
    market_relevance = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # 关系：与论文的关联
    paper_associations = relationship(
        "PaperSubstanceAssociation",
        back_populates="substance",
        cascade="all, delete-orphan"
    )

    class Config:
        from_attributes = True
