# -*- coding: utf-8 -*-
"""用户路由模块"""
from flask import Blueprint, request, jsonify
from models.user import UserModel
import jwt
import os
import json

# 获取项目根目录
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JWT_SECRET_KEY = 'ink-jwt-secret-key-2024-secure-key-minimum-32-bytes'
JWT_ALGORITHM = 'HS256'

# 创建蓝图
user_bp = Blueprint('user', __name__, url_prefix='/api/user')


@user_bp.route('/info', methods=['GET'])
def get_user_info():
    """获取用户信息接口 - 从 JWT token 中解析用户名并查询数据库"""
    # 从请求头获取 token
    auth_header = request.headers.get('Authorization', '')
    
    if not auth_header:
        return jsonify({'code': 401, 'msg': '未授权'}), 401
    
    # 解析 token（支持 "Bearer <token>" 或直接 "<token>" 格式）
    token = auth_header
    if auth_header.startswith('Bearer '):
        token = auth_header[7:]
    
    try:
        # 解码 JWT token
        payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=[JWT_ALGORITHM])
        username = payload.get('username')
        
        if not username:
            return jsonify({'code': 401, 'msg': 'Token 无效'}), 401
        
        # 从数据库查询用户信息
        user = UserModel.get_by_username(username)
        
        if user:
            # 解析 roles 和 buttons 字段（JSON 字符串转列表）
            roles_str = user.get('roles', '[]')
            buttons_str = user.get('buttons', '[]')
            try:
                roles = json.loads(roles_str) if roles_str else []
            except json.JSONDecodeError:
                roles = ['admin']
            try:
                buttons = json.loads(buttons_str) if buttons_str else []
            except json.JSONDecodeError:
                buttons = ['B_CODE1', 'B_CODE2', 'B_CODE3']
            
            return jsonify({
                'code': 200,
                'msg': '请求成功',
                'data': {
                    'userId': user['id'],
                    'userName': user['username'],
                    'email': user['email'],
                    'roles': roles,
                    'buttons': buttons
                }
            })
        
        return jsonify({'code': 404, 'msg': '用户不存在'}), 404
        
    except jwt.ExpiredSignatureError:
        return jsonify({'code': 401, 'msg': 'Token 已过期'}), 401
    except jwt.InvalidTokenError:
        return jsonify({'code': 401, 'msg': 'Token 无效'}), 401
