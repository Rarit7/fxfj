"""论文数据验证模式"""
from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field


class PaperBase(BaseModel):
    """论文基础模式"""
    title_en: str = Field(..., description="论文原始标题（英文）")
    title_zh: Optional[str] = Field(None, description="论文中文标题")
    authors: Optional[str] = Field(None, description="作者列表（JSON格式）")
    journal: Optional[str] = Field(None, description="发表期刊")
    doi: Optional[str] = Field(None, description="DOI")
    publish_date: Optional[datetime] = Field(None, description="发表日期")
    abstract_en: Optional[str] = Field(None, description="原始摘要（英文）")
    abstract_zh: Optional[str] = Field(None, description="中文摘要")
    summary: Optional[str] = Field(None, description="论文总结")
    citation_info: Optional[Dict[str, Any]] = Field(None, description="引用信息（JSON）")
    relevance_score: Optional[int] = Field(None, ge=0, le=100, description="相关性评分（0-100）")
    url: Optional[str] = Field(None, description="论文访问链接")


class PaperCreate(PaperBase):
    """创建论文模式"""
    title_en: str = Field(..., description="论文原始标题（英文）")


class PaperUpdate(BaseModel):
    """更新论文模式"""
    title_en: Optional[str] = None
    title_zh: Optional[str] = None
    authors: Optional[str] = None
    journal: Optional[str] = None
    doi: Optional[str] = None
    publish_date: Optional[datetime] = None
    abstract_en: Optional[str] = None
    abstract_zh: Optional[str] = None
    summary: Optional[str] = None
    citation_info: Optional[Dict[str, Any]] = None
    relevance_score: Optional[int] = Field(None, ge=0, le=100)
    url: Optional[str] = None


class Paper(PaperBase):
    """论文响应模式"""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class PaperWithAssociations(Paper):
    """带有物质关联的论文响应模式"""
    substance_associations: List['PaperSubstanceAssociationResponse'] = Field(
        default_factory=list,
        description="相关的物质关联"
    )

    class Config:
        from_attributes = True
