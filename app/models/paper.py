"""论文数据模型"""
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class Paper(Base):
    """学术论文模型"""
    __tablename__ = "papers"

    id = Column(Integer, primary_key=True, index=True)
    # 论文标题和翻译
    title_en = Column(String(500), index=True, nullable=False)  # 论文原始标题
    title_zh = Column(String(500), index=True, nullable=True)   # 论文中文标题

    # 作者和出版信息
    authors = Column(Text, nullable=True)  # JSON存储作者列表
    journal = Column(String(255), nullable=True)

    # 唯一标识符
    doi = Column(String(100), unique=True, nullable=True, index=True)

    # 发表日期
    publish_date = Column(DateTime, nullable=True)

    # 摘要信息
    abstract_en = Column(Text, nullable=True)  # 原始摘要（英文）
    abstract_zh = Column(Text, nullable=True)  # 中文摘要

    # 总结字段
    summary = Column(Text, nullable=True)  # 论文总结

    # 引用信息（JSON格式）
    citation_info = Column(JSON, nullable=True)  # 存储引用统计信息

    # 相关性
    relevance_score = Column(Integer, nullable=True)  # 0-100相关性评分

    # 访问链接
    url = Column(String(500), nullable=True)

    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # 关系：与物质的关联
    substance_associations = relationship(
        "PaperSubstanceAssociation",
        back_populates="paper",
        cascade="all, delete-orphan"
    )

    class Config:
        from_attributes = True
