#!/bin/bash
#
# 启动脚本 - 自动激活 conda 虚拟环境并启动 FastAPI 应用
#

# 获取脚本所在目录
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# 虚拟环境名称
CONDA_ENV="wh"

# 检查 conda 是否可用
if ! command -v conda &> /dev/null; then
    echo "❌ 错误: 找不到 conda 命令"
    echo "   请确保已安装 Anaconda 或 Miniconda"
    exit 1
fi

# 检查虚拟环境是否存在
if ! conda env list | grep -q "^$CONDA_ENV "; then
    echo "❌ 错误: conda 虚拟环境 '$CONDA_ENV' 不存在"
    echo "   请先创建虚拟环境: conda create -n $CONDA_ENV python=3.10"
    exit 1
fi

echo "✓ 激活 conda 虚拟环境: $CONDA_ENV"
echo ""

# 初始化 conda shell 集成
eval "$(conda shell.bash hook)"

# 激活虚拟环境
conda activate "$CONDA_ENV"

echo "✓ 已进入虚拟环境: $CONDA_ENV"
echo ""
echo "=========================================="
echo "  启动 FastAPI 应用（后台模式）"
echo "=========================================="
echo ""

# 启动日志文件路径
LOG_FILE="$SCRIPT_DIR/logs/app.log"
ERROR_LOG_FILE="$SCRIPT_DIR/logs/app_error.log"

# 创建日志目录
mkdir -p "$SCRIPT_DIR/logs"

echo "📝 日志文件: $LOG_FILE"
echo "📝 错误日志: $ERROR_LOG_FILE"
echo ""

# 使用 nohup 在后台启动 FastAPI 应用
nohup python run_server.py > "$LOG_FILE" 2> "$ERROR_LOG_FILE" &

# 获取进程 ID
APP_PID=$!

# 等待一秒，确保应用已启动
sleep 1

# 检查应用是否成功启动
if kill -0 $APP_PID 2>/dev/null; then
    echo -e "\033[0;32m✓ 应用已成功启动（后台运行）\033[0m"
    echo -e "\033[0;32m✓ 进程 ID: $APP_PID\033[0m"
    echo ""
    echo "=========================================="
    echo "  应用信息"
    echo "=========================================="
    echo "🔗 Web 页面: http://localhost:8981"
    echo "🔗 API 文档: http://localhost:8981/docs"
    echo "🔗 ReDoc: http://localhost:8981/redoc"
    echo ""
    echo "停止应用，请运行: ./stop.sh"
    echo "查看日志，请运行: tail -f logs/app.log"
    echo ""
else
    echo -e "\033[0;31m✗ 应用启动失败\033[0m"
    echo "请检查日志文件: $ERROR_LOG_FILE"
    exit 1
fi
