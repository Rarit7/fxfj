"""物质 API 路由"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.substance import Substance as SubstanceModel
from app.schemas.substance import Substance, SubstanceCreate, SubstanceUpdate

router = APIRouter(
    prefix="/api/v1/substances",
    tags=["substances"],
    responses={404: {"description": "Not found"}},
)


@router.get("/categories/list", response_model=list[str])
async def get_categories(db: Session = Depends(get_db)):
    """获取所有分类"""
    categories = db.query(SubstanceModel.category).distinct().all()
    return [cat[0] for cat in categories if cat[0]]


@router.get("", response_model=list[Substance])
async def get_substances(
    skip: int = 0,
    limit: int = 100,
    category: str = None,
    db: Session = Depends(get_db)
):
    """获取物质列表"""
    query = db.query(SubstanceModel)

    if category:
        query = query.filter(SubstanceModel.category == category)

    substances = query.offset(skip).limit(limit).all()
    return substances


@router.get("/{substance_id}", response_model=Substance)
async def get_substance(
    substance_id: int,
    db: Session = Depends(get_db)
):
    """获取单个物质详情"""
    # substance_id must be an integer, so this won't match /substance_detail.html
    substance = db.query(SubstanceModel).filter(
        SubstanceModel.id == substance_id
    ).first()

    if not substance:
        raise HTTPException(status_code=404, detail="物质不存在")

    return substance


@router.get("/search/by-name", response_model=list[Substance])
async def search_by_name(
    name: str,
    db: Session = Depends(get_db)
):
    """按名称搜索物质"""
    substances = db.query(SubstanceModel).filter(
        (SubstanceModel.english_name.ilike(f"%{name}%")) |
        (SubstanceModel.chinese_name.ilike(f"%{name}%"))
    ).all()

    return substances


@router.post("", response_model=Substance)
async def create_substance(
    substance: SubstanceCreate,
    db: Session = Depends(get_db)
):
    """创建新物质"""
    db_substance = SubstanceModel(**substance.dict())
    db.add(db_substance)
    db.commit()
    db.refresh(db_substance)
    return db_substance


@router.put("/{substance_id}", response_model=Substance)
async def update_substance(
    substance_id: int,
    substance: SubstanceUpdate,
    db: Session = Depends(get_db)
):
    """更新物质信息"""
    db_substance = db.query(SubstanceModel).filter(
        SubstanceModel.id == substance_id
    ).first()

    if not db_substance:
        raise HTTPException(status_code=404, detail="物质不存在")

    update_data = substance.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_substance, key, value)

    db.add(db_substance)
    db.commit()
    db.refresh(db_substance)
    return db_substance


@router.delete("/{substance_id}")
async def delete_substance(
    substance_id: int,
    db: Session = Depends(get_db)
):
    """删除物质"""
    db_substance = db.query(SubstanceModel).filter(
        SubstanceModel.id == substance_id
    ).first()

    if not db_substance:
        raise HTTPException(status_code=404, detail="物质不存在")

    db.delete(db_substance)
    db.commit()

    return {"message": "物质已删除"}
