"""论文与物质关联数据验证模式"""
from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field


class PaperSubstanceAssociationBase(BaseModel):
    """关联基础模式"""
    paper_id: int = Field(..., description="论文ID")
    substance_id: int = Field(..., description="物质ID")
    relevance_score: Optional[float] = Field(None, ge=0, le=1, description="相关性评分（0-1）")
    relevance_reason: Optional[str] = Field(None, description="相关性原因说明")
    mention_count: int = Field(default=1, ge=1, description="提及次数")
    mention_context: Optional[List[str]] = Field(None, description="提及上下文")
    association_type: Optional[str] = Field(
        None,
        description="关联类型：direct（直接）、indirect（间接）、potential（潜在）"
    )
    source: Optional[str] = Field(None, description="数据来源")
    notes: Optional[str] = Field(None, description="额外备注")


class PaperSubstanceAssociationCreate(PaperSubstanceAssociationBase):
    """创建关联模式"""
    paper_id: int = Field(..., description="论文ID")
    substance_id: int = Field(..., description="物质ID")


class PaperSubstanceAssociationUpdate(BaseModel):
    """更新关联模式"""
    relevance_score: Optional[float] = Field(None, ge=0, le=1)
    relevance_reason: Optional[str] = None
    mention_count: Optional[int] = Field(None, ge=1)
    mention_context: Optional[List[str]] = None
    association_type: Optional[str] = None
    source: Optional[str] = None
    notes: Optional[str] = None


class PaperSubstanceAssociationResponse(PaperSubstanceAssociationBase):
    """关联响应模式"""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class PaperSubstanceAssociationWithDetails(PaperSubstanceAssociationResponse):
    """带有详细信息的关联响应模式"""
    paper: Optional['PaperResponse'] = None
    substance: Optional['SubstanceResponse'] = None

    class Config:
        from_attributes = True


# 导入必要的响应模式
from app.schemas.paper import Paper as PaperResponse
from app.schemas.substance import Substance as SubstanceResponse


# 更新前向引用
PaperSubstanceAssociationWithDetails.model_rebuild()
