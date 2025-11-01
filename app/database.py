"""数据库配置"""
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 加载 .env 文件
load_dotenv()

# 从环境变量读取数据库URL
# 格式: mysql+mysqldb://user:password@host:port/database
# 或使用 SQLite 用于开发: sqlite:///./test.db
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+mysqldb://root:@localhost/anti_doping_db"
)

# 根据数据库类型配置连接引擎
if DATABASE_URL.startswith("sqlite"):
    # SQLite 用于本地开发测试
    engine = create_engine(
        DATABASE_URL, connect_args={"check_same_thread": False}
    )
elif DATABASE_URL.startswith(("mysql+mysqldb", "mysql+pymysql")):
    # MariaDB / MySQL 配置
    engine = create_engine(
        DATABASE_URL,
        echo=False,
        pool_pre_ping=True,      # 连接池检查连接有效性
        pool_recycle=3600        # 连接回收时间(秒)
    )
else:
    # PostgreSQL 备用配置
    engine = create_engine(DATABASE_URL, echo=False)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """获取数据库会话"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
