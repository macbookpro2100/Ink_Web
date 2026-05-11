# -*- coding: utf-8 -*-
"""API 路由注册模块"""
from flask import Blueprint

# 创建 API 蓝图
api_bp = Blueprint('api', __name__)

# 导入并注册各个子路由
from routes.auth import auth_bp
from routes.user import user_bp
from routes.product import product_bp


def register_routes(app):
    """注册所有路由"""
    # 注册 API 蓝图
    app.register_blueprint(api_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(product_bp)
