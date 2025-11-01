#!/usr/bin/env python3
"""
启动 FastAPI 应用服务器
监听端口: 8981
"""

import sys
import uvicorn

if __name__ == "__main__":

    # 启动服务器
    from app.main import app

    print("="*60)
    print("  启动 FastAPI 应用")
    print("="*60)
    print("\n📍 反兴奋剂主题网站")
    print("   Web 页面: http://localhost:8981")
    print("   API 文档: http://localhost:8981/docs")
    print("   ReDoc: http://localhost:8981/redoc")
    print("\n✨ 按 Ctrl+C 停止服务\n")

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8981,
        log_level="info"
    )
