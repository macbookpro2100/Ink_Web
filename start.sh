#!/bin/bash

# ==================== 配置 ====================
PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
VUE_DIR="$PROJECT_DIR/art-design-pro"
FLASK_APP="$PROJECT_DIR/app.py"
BUILD_REQUIRED=true

# ==================== 颜色输出 ====================
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo "=========================================="
echo "  🚀 Ink 服务启动脚本"
echo "=========================================="

# ==================== 1. 构建 Vue 前端 ====================
echo ""
echo "${YELLOW}📦 检查 Vue 前端构建...${NC}"

cd "$VUE_DIR"

# 检查 node_modules 是否存在
if [ ! -d "node_modules" ]; then
    echo "${YELLOW}⚠️  node_modules 不存在，正在安装依赖...${NC}"
    pnpm install
    if [ $? -ne 0 ]; then
        echo "${RED}❌ 依赖安装失败，请检查后重试。${NC}"
        exit 1
    fi
fi

# 检查 dist 目录是否存在且不为空
if [ -d "dist" ] && [ -f "dist/index.html" ]; then
    echo "${GREEN}✅ dist 目录已存在，跳过构建。${NC}"
    BUILD_REQUIRED=false
else
    echo "${YELLOW}🔨 正在构建 Vue 前端 (vue-tsc + vite build)...${NC}"
    pnpm build
    if [ $? -ne 0 ]; then
        echo "${RED}❌ Vue 前端构建失败。${NC}"
        exit 1
    fi
    echo "${GREEN}✅ Vue 前端构建完成。${NC}"
fi

# ==================== 2. 启动 Flask 后端 ====================
echo ""
echo "${GREEN}📡 启动 Flask-SocketIO 服务器...${NC}"

cd "$PROJECT_DIR"

# 检查 Python 虚拟环境
if [ -d "$PROJECT_DIR/.venv" ]; then
    echo "${GREEN}✅ 发现虚拟环境，激活中...${NC}"
    source "$PROJECT_DIR/.venv/bin/activate"
fi

# 启动 ROS2 桥接
ROS_PID=""
if [ -f "/opt/ros/humble/setup.bash" ]; then
    source /opt/ros/humble/setup.bash
elif [ -f "/opt/ros/foxy/setup.bash" ]; then
    source /opt/ros/foxy/setup.bash
else
    echo "${YELLOW}⚠️  未检测到 ROS2 环境 (/opt/ros/humble 或 /opt/ros/foxy)，跳过 ROS2 桥接。${NC}"
fi

if [ -n "$ROS_HOME" ] || command -v ros2 &> /dev/null; then
    echo "${YELLOW}🤖 启动 ROS2 桥接节点...${NC}"
    python ros2_bridge.py &
    ROS_PID=$!
fi

# 启动 Flask
python "$FLASK_APP" &
FLASK_PID=$!

echo ""
echo "=========================================="
echo "  ✅ 服务已启动!"
echo "=========================================="
#echo "   - Web 界面:    http://localhost:3006"
echo "   - Flask API:   http://localhost:5000"
echo "   - Flask PID:   $FLASK_PID"
if [ -n "$ROS_PID" ]; then
    echo "   - ROS2 Bridge: PID $ROS_PID"
fi
echo "=========================================="
echo "   按 Ctrl+C 停止所有服务"
echo "=========================================="

# 等待所有后台进程
wait