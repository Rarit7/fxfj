"""物质数据验证模式"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class SubstanceBase(BaseModel):
    """物质基础模式"""
    english_name: str
    chinese_name: Optional[str] = None
    cas_number: Optional[str] = None
    molecular_formula: Optional[str] = None
    molecular_weight: Optional[str] = None
    category: str
    wada_list_entry: Optional[str] = None
    detection_window: Optional[str] = None
    main_metabolites: Optional[str] = None
    detection_methods: Optional[str] = None
    market_relevance: Optional[str] = None


class SubstanceCreate(SubstanceBase):
    """创建物质模式"""
    pass


class SubstanceUpdate(BaseModel):
    """更新物质模式"""
    english_name: Optional[str] = None
    chinese_name: Optional[str] = None
    cas_number: Optional[str] = None
    molecular_formula: Optional[str] = None
    molecular_weight: Optional[str] = None
    category: Optional[str] = None
    wada_list_entry: Optional[str] = None
    detection_window: Optional[str] = None
    main_metabolites: Optional[str] = None
    detection_methods: Optional[str] = None
    market_relevance: Optional[str] = None


class Substance(SubstanceBase):
    """物质响应模式"""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
