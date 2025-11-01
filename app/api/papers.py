"""
论文 API 端点
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Paper, Substance, PaperSubstanceAssociation
from app.schemas import Paper as PaperSchema, PaperWithAssociations

router = APIRouter(prefix="/api/v1", tags=["papers"])


@router.get("/substances/{substance_id}/papers", response_model=list[dict])
def get_papers_by_substance(substance_id: int, db: Session = Depends(get_db)):
    """
    获取某物质相关的所有论文

    Args:
        substance_id: 物质ID

    Returns:
        论文列表及其关联信息
    """
    # 验证物质是否存在
    substance = db.query(Substance).filter(Substance.id == substance_id).first()
    if not substance:
        raise HTTPException(status_code=404, detail="物质不存在")

    # 查询关联
    associations = db.query(PaperSubstanceAssociation).filter(
        PaperSubstanceAssociation.substance_id == substance_id
    ).all()

    # 构建响应数据
    papers_data = []
    for assoc in associations:
        paper = assoc.paper
        paper_info = {
            "id": paper.id,
            "title_en": paper.title_en,
            "title_zh": paper.title_zh,
            "authors": paper.authors,
            "journal": paper.journal,
            "doi": paper.doi,
            "publish_date": paper.publish_date,
            "abstract_en": paper.abstract_en,
            "abstract_zh": paper.abstract_zh,
            "summary": paper.summary,
            "citation_info": paper.citation_info,
            "relevance_score": paper.relevance_score,
            "url": paper.url,
            "created_at": paper.created_at,
            "updated_at": paper.updated_at,
            # 添加关联信息
            "association": {
                "id": assoc.id,
                "relevance_score": assoc.relevance_score,
                "relevance_reason": assoc.relevance_reason,
                "mention_count": assoc.mention_count,
                "mention_context": assoc.mention_context,
                "association_type": assoc.association_type,
                "source": assoc.source,
                "notes": assoc.notes,
            }
        }
        papers_data.append(paper_info)

    return papers_data


@router.get("/papers/{paper_id}", response_model=dict)
def get_paper(paper_id: int, db: Session = Depends(get_db)):
    """
    获取单篇论文详细信息及其所有物质关联

    Args:
        paper_id: 论文ID

    Returns:
        论文详细信息及物质关联
    """
    paper = db.query(Paper).filter(Paper.id == paper_id).first()
    if not paper:
        raise HTTPException(status_code=404, detail="论文不存在")

    # 获取所有关联
    associations = db.query(PaperSubstanceAssociation).filter(
        PaperSubstanceAssociation.paper_id == paper_id
    ).all()

    substances = []
    for assoc in associations:
        substance = assoc.substance
        substance_info = {
            "id": substance.id,
            "english_name": substance.english_name,
            "chinese_name": substance.chinese_name,
            "category": substance.category,
            "association": {
                "relevance_score": assoc.relevance_score,
                "relevance_reason": assoc.relevance_reason,
                "association_type": assoc.association_type,
            }
        }
        substances.append(substance_info)

    return {
        "id": paper.id,
        "title_en": paper.title_en,
        "title_zh": paper.title_zh,
        "authors": paper.authors,
        "journal": paper.journal,
        "doi": paper.doi,
        "publish_date": paper.publish_date,
        "abstract_en": paper.abstract_en,
        "abstract_zh": paper.abstract_zh,
        "summary": paper.summary,
        "citation_info": paper.citation_info,
        "relevance_score": paper.relevance_score,
        "url": paper.url,
        "created_at": paper.created_at,
        "updated_at": paper.updated_at,
        "substances": substances
    }


@router.get("/papers", response_model=list[dict])
def list_papers(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    """
    获取论文列表（分页）

    Args:
        skip: 跳过的记录数
        limit: 返回的最大记录数

    Returns:
        论文列表
    """
    papers = db.query(Paper).offset(skip).limit(limit).all()
    return [
        {
            "id": p.id,
            "title_en": p.title_en,
            "title_zh": p.title_zh,
            "journal": p.journal,
            "publish_date": p.publish_date,
            "doi": p.doi,
            "url": p.url,
        }
        for p in papers
    ]


@router.get("/papers/search", response_model=list[dict])
def search_papers(q: str = "", db: Session = Depends(get_db)):
    """
    搜索论文

    Args:
        q: 搜索关键词

    Returns:
        匹配的论文列表
    """
    if not q:
        raise HTTPException(status_code=400, detail="搜索词不能为空")

    papers = db.query(Paper).filter(
        (Paper.title_en.ilike(f"%{q}%")) |
        (Paper.title_zh.ilike(f"%{q}%")) |
        (Paper.abstract_en.ilike(f"%{q}%")) |
        (Paper.abstract_zh.ilike(f"%{q}%"))
    ).limit(20).all()

    return [
        {
            "id": p.id,
            "title_en": p.title_en,
            "title_zh": p.title_zh,
            "journal": p.journal,
            "doi": p.doi,
        }
        for p in papers
    ]
