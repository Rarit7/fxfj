#!/bin/bash
#
# 停止脚本 - 关闭 FastAPI 应用
#

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}=========================================="
echo "  兴奋剂物质知识库关闭脚本"
echo "==========================================${NC}"
echo ""

# 尝试关闭运行在 8981 端口的进程
PORT=8981

# 检查是否有进程在该端口上运行
if lsof -i :$PORT &> /dev/null; then
    echo -e "${YELLOW}正在关闭运行在端口 $PORT 的应用...${NC}"

    # 获取占用端口的进程 ID
    PID=$(lsof -ti:$PORT)

    if [ -n "$PID" ]; then
        # 先尝试优雅关闭
        echo "发送 SIGTERM 信号到进程 $PID..."
        kill -TERM $PID 2>/dev/null

        # 等待进程关闭（最多10秒）
        for i in {1..10}; do
            if ! kill -0 $PID 2>/dev/null; then
                echo -e "${GREEN}✓ 应用已成功关闭${NC}"
                exit 0
            fi
            sleep 1
        done

        # 如果优雅关闭失败，则强制关闭
        echo -e "${YELLOW}优雅关闭超时，强制关闭进程...${NC}"
        kill -KILL $PID 2>/dev/null

        if [ $? -eq 0 ]; then
            echo -e "${GREEN}✓ 应用已强制关闭${NC}"
        else
            echo -e "${RED}✗ 关闭应用失败${NC}"
            exit 1
        fi
    fi
else
    echo -e "${YELLOW}⚠ 端口 $PORT 上没有运行的应用${NC}"
fi

# 尝试关闭所有运行在虚拟环境中的 Python FastAPI 进程
echo ""
echo -e "${YELLOW}搜索并关闭所有相关的 FastAPI 进程...${NC}"

# 查找运行 FastAPI 或 uvicorn 的 Python 进程
PIDS=$(pgrep -f "uvicorn|run_server.py" | grep -v "$$")

if [ -n "$PIDS" ]; then
    for PID in $PIDS; do
        echo "关闭进程 $PID..."
        kill -TERM $PID 2>/dev/null

        # 等待进程关闭
        for i in {1..5}; do
            if ! kill -0 $PID 2>/dev/null; then
                break
            fi
            sleep 1
        done

        # 如果仍未关闭，强制杀死
        if kill -0 $PID 2>/dev/null; then
            kill -KILL $PID 2>/dev/null
        fi
    done
    echo -e "${GREEN}✓ 所有相关进程已关闭${NC}"
else
    echo -e "${YELLOW}⚠ 没有找到运行的 FastAPI 进程${NC}"
fi

echo ""
echo -e "${BLUE}=========================================="
echo "  关闭完成"
echo "==========================================${NC}"
echo -e "${NC}"
