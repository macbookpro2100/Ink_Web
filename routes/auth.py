# -*- coding: utf-8 -*-
"""认证路由模块"""
from flask import Blueprint, request, jsonify
import hashlib
import sqlite3
import os
import jwt
import datetime

# 获取项目根目录
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATABASE = os.path.join(BASE_DIR, 'database', 'ink.db')

# JWT 配置
JWT_SECRET_KEY = 'ink-jwt-secret-key-2024-secure-key-minimum-32-bytes'
JWT_ALGORITHM = 'HS256'
JWT_EXPIRATION_HOURS = 24

# 创建蓝图
auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')


def get_db():
    """获取数据库连接"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_token(username: str) -> str:
    """创建 JWT token"""
    payload = {
        'username': username,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=JWT_EXPIRATION_HOURS),
        'iat': datetime.datetime.utcnow()
    }
    return jwt.encode(payload, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)


def verify_password(plain_password: str, password_hash: str) -> bool:
    """验证密码（使用 SHA256 哈希）"""
    computed_hash = hashlib.sha256(plain_password.encode()).hexdigest()
    return computed_hash == password_hash


@auth_bp.route('/login', methods=['POST'])
def login():
    """用户登录接口 - 从数据库查找用户"""
    data = request.get_json() or {}
    
    username = data.get('userName', '')
    password = data.get('password', '')
    
    if not username or not password:
        return jsonify({'code': 400, 'msg': '用户名和密码不能为空'}), 400
    
    # 获取数据库连接
    db = get_db()
    cursor = db.cursor()
    
    try:
        # 从数据库查找用户
        cursor.execute('SELECT * FROM users WHERE username = ? AND is_active = 1', (username,))
        user = cursor.fetchone()
        
        if user:
            # 验证密码
            password_hash = hashlib.sha256(password.encode()).hexdigest()
            
            if user['password_hash'] == password_hash:
                # 创建 JWT token
                token = create_token(username)
                
                # 返回登录成功响应
                return jsonify({
                    'code': 200,
                    'msg': '登录成功',
                    'data': {
                        'token': token,
                        'refreshToken': token  # 简化实现，实际项目中应使用独立的 refresh token
                    }
                })
        
        return jsonify({'code': 401, 'msg': '用户名或密码错误'}), 401
    finally:
        db.close()


@auth_bp.route('/register', methods=['POST'])
def register():
    """用户注册接口 - 将用户信息保存到数据库"""
    data = request.get_json() or {}
    
    username = data.get('username', '')
    password = data.get('password', '')
    email = data.get('email', f"{username}@ink.com")
    
    if not username or not password:
        return jsonify({'code': 400, 'msg': '用户名和密码不能为空'}), 400
    
    # 密码长度验证
    if len(password) < 6:
        return jsonify({'code': 400, 'msg': '密码长度不能少于6位'}), 400
    
    # 获取数据库连接
    db = get_db()
    cursor = db.cursor()
    
    try:
        # 检查用户名是否已存在
        cursor.execute('SELECT id FROM users WHERE username = ?', (username,))
        existing_user = cursor.fetchone()
        
        if existing_user:
            return jsonify({'code': 400, 'msg': '用户名已存在'}), 400
        
        # 计算密码哈希
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        
        # 插入新用户
        cursor.execute('''
            INSERT INTO users (username, email, password_hash, created_at, is_active)
            VALUES (?, ?, ?, datetime('now'), 1)
        ''', (username, email, password_hash))
        db.commit()
        
        return jsonify({'code': 200, 'msg': '注册成功'})
    except Exception as e:
        db.rollback()
        return jsonify({'code': 500, 'msg': f'注册失败: {str(e)}'}), 500
    finally:
        db.close()