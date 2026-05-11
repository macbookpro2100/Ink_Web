# -*- coding: utf-8 -*-
"""用户模型 - 数据库操作封装"""
import sqlite3
import os
from typing import Dict, List, Optional, Any

# 获取项目根目录
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATABASE = os.path.join(BASE_DIR, 'database', 'ink.db')


class UserModel:
    """用户数据模型"""
    
    @staticmethod
    def get_connection() -> sqlite3.Connection:
        """获取数据库连接"""
        conn = sqlite3.connect(DATABASE)
        conn.row_factory = sqlite3.Row
        return conn
    
    @staticmethod
    def create_table():
        """创建用户表"""
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username VARCHAR(50) UNIQUE NOT NULL,
                email VARCHAR(100) UNIQUE NOT NULL,
                password_hash VARCHAR(255) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                is_active INTEGER DEFAULT 1
            )
        ''')
        
        conn.commit()
        conn.close()
    
    @staticmethod
    def create(username: str, email: str, password_hash: str) -> Optional[Dict[str, Any]]:
        """创建新用户"""
        conn = UserModel.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO users (username, email, password_hash, created_at, is_active)
                VALUES (?, ?, ?, datetime('now'), 1)
            ''', (username, email, password_hash))
            conn.commit()
            
            user_id = cursor.lastrowid
            cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
            row = cursor.fetchone()
            return dict(row) if row else None
        except sqlite3.IntegrityError:
            return None
        finally:
            conn.close()
    
    @staticmethod
    def get_all() -> List[Dict[str, Any]]:
        """获取所有活跃用户"""
        conn = UserModel.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, username, email, created_at FROM users WHERE is_active = 1')
        users = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return users
    
    @staticmethod
    def get_by_id(user_id: int) -> Optional[Dict[str, Any]]:
        """根据ID获取用户"""
        conn = UserModel.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE id = ? AND is_active = 1', (user_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    @staticmethod
    def get_by_username(username: str) -> Optional[Dict[str, Any]]:
        """根据用户名获取用户"""
        conn = UserModel.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ? AND is_active = 1', (username,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    @staticmethod
    def update(user_id: int, **kwargs) -> Optional[Dict[str, Any]]:
        """更新用户信息"""
        if not kwargs:
            return None
        
        # 移除不允许更新的字段
        kwargs.pop('id', None)
        kwargs.pop('username', None)  # username 不允许更新
        kwargs.pop('created_at', None)
        kwargs.pop('updated_at', None)
        kwargs.pop('is_active', None)
        
        if not kwargs:
            return None
        
        # 构建更新语句
        set_clause = ', '.join([f'{key} = ?' for key in kwargs.keys()])
        values = list(kwargs.values())
        values.append(user_id)
        
        conn = UserModel.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(f'''
                UPDATE users 
                SET {set_clause}, updated_at = datetime('now')
                WHERE id = ?
            ''', values)
            conn.commit()
            
            if cursor.rowcount > 0:
                cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
                row = cursor.fetchone()
                return dict(row) if row else None
            return None
        finally:
            conn.close()
    
    @staticmethod
    def delete(user_id: int) -> bool:
        """软删除用户"""
        conn = UserModel.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('UPDATE users SET is_active = 0, updated_at = datetime("now") WHERE id = ?', (user_id,))
        conn.commit()
        
        success = cursor.rowcount > 0
        conn.close()
        return success