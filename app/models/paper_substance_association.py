"""论文与兴奋剂物质关联模型"""
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Float, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class PaperSubstanceAssociation(Base):
    """论文与兴奋剂物质的关联表"""
    __tablename__ = "paper_substance_associations"

    id = Column(Integer, primary_key=True, index=True)

    # 外键关系
    paper_id = Column(Integer, ForeignKey("papers.id", ondelete="CASCADE"), index=True, nullable=False)
    substance_id = Column(Integer, ForeignKey("substances.id", ondelete="CASCADE"), index=True, nullable=False)

    # 关联信息
    relevance_score = Column(Float, nullable=True)  # 0-1之间的相关性评分
    relevance_reason = Column(Text, nullable=True)  # 相关性原因说明

    # 提及信息
    mention_count = Column(Integer, default=1)  # 论文中提及次数
    mention_context = Column(JSON, nullable=True)  # 提及上下文（JSON数组）

    # 关联强度
    association_type = Column(String(50), nullable=True)  # 关联类型：direct（直接）, indirect（间接）, potential（潜在）

    # 数据来源和备注
    source = Column(String(100), nullable=True)  # 数据来源
    notes = Column(Text, nullable=True)  # 额外备注

    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # 关系
    paper = relationship("Paper", back_populates="substance_associations")
    substance = relationship("Substance", back_populates="paper_associations")

    class Config:
        from_attributes = True
