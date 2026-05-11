# -*- coding: utf-8 -*-
"""路由注册模块"""
from flask import Blueprint, send_from_directory
import os

# 获取项目根目录
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 创建主蓝图
main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    """首页 - 重定向到 art-design-pro 项目主页"""
    return send_from_directory(os.path.join(BASE_DIR, 'art-design-pro', 'dist'), 'index.html')


@main_bp.route('/api/health')
def health_check():
    """健康检查接口"""
    return {'status': 'ok'}
