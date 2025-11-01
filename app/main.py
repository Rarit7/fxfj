"""FastAPI 应用主入口"""
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.database import engine, Base
from app.api import substances, papers

# 创建FastAPI应用
app = FastAPI(
    title="兴奋剂物质知识库",
    description="兴奋剂物质综合知识库平台",
    version="0.1.0",
)

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 获取前端目录
frontend_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'frontend')

# 定义前端页面路由（必须在API路由之前）
@app.get("/")
async def root():
    """根路由 - 返回主页HTML"""
    index_file = os.path.join(frontend_dir, 'index.html')
    if os.path.exists(index_file):
        return FileResponse(index_file, media_type="text/html")
    return {
        "name": "兴奋剂物质知识库",
        "version": "0.1.0",
        "status": "running",
        "docs": "http://localhost:8981/docs"
    }


@app.get("/substances.html")
async def substances_page():
    """物质库页面"""
    substances_file = os.path.join(frontend_dir, 'substances.html')
    if os.path.exists(substances_file):
        return FileResponse(substances_file, media_type="text/html")
    return {"error": "Page not found"}


@app.get("/substance_detail.html")
async def substance_detail_page():
    """物质详情页面"""
    detail_file = os.path.join(frontend_dir, 'substance_detail.html')
    if os.path.exists(detail_file):
        return FileResponse(detail_file, media_type="text/html")
    return {"error": "Page not found"}


@app.get("/detail.html")
async def detail_page():
    """物质详情页面（兼容旧路由）"""
    detail_file = os.path.join(frontend_dir, 'substance_detail.html')
    if os.path.exists(detail_file):
        return FileResponse(detail_file, media_type="text/html")
    return {"error": "Page not found"}


# 注册API路由（必须在前端页面路由之后）
app.include_router(substances.router)
app.include_router(papers.router)

# 挂载静态文件目录
if os.path.exists(frontend_dir):
    app.mount("/static", StaticFiles(directory=frontend_dir), name="static")


@app.on_event("startup")
async def startup_event():
    """应用启动事件"""
    try:
        # 创建所有数据库表
        Base.metadata.create_all(bind=engine)
        print("✓ 数据库表创建成功")
    except Exception as e:
        print(f"⚠️  数据库连接警告: {e}")
        print("   应用将继续运行，但不会创建数据库表")


@app.get("/hello")
async def hello_world():
    """HelloWorld 页面"""
    return {
        "message": "Hello World!",
        "service": "whfxfj",
        "status": "active"
    }


@app.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "healthy"}


@app.get("/api/v1/info")
async def api_info():
    """API信息"""
    return {
        "api_version": "v1",
        "endpoints": {
            "substances": "/api/v1/substances",
            "papers": "/api/v1/papers",
            "products": "/api/v1/products",
            "cases": "/api/v1/cases",
        },
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8981)
