"""违规案例模型"""
from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
from app.database import Base


class ViolationCase(Base):
    """违规案例模型"""
    __tablename__ = "violation_cases"

    id = Column(Integer, primary_key=True, index=True)
    case_id = Column(String(100), unique=True, index=True)
    athlete_name = Column(String(255), index=True)
    sport = Column(String(100))
    incident_date = Column(DateTime)
    organization = Column(String(255))
    punishment = Column(String(255))
    prohibited_substance = Column(String(255), index=True)
    detection_method = Column(String(255), nullable=True)
    evidence_type = Column(Text, nullable=True)  # 检测报告、取证报告、媒体报道
    case_description = Column(Text)
    source_url = Column(String(500), nullable=True)
    case_status = Column(String(50), default="recorded")  # recorded, reviewed, closed
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    class Config:
        from_attributes = True
