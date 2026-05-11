# -*- coding: utf-8 -*-
"""商品模型 - 数据库操作封装"""
import sqlite3
import os
import sys
from typing import Dict, List, Optional, Any

# 获取项目根目录
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATABASE = os.path.join(BASE_DIR, 'database', 'ink.db')


class ProductModel:
    """商品数据模型"""
    
    @staticmethod
    def get_connection() -> sqlite3.Connection:
        """获取数据库连接"""
        conn = sqlite3.connect(DATABASE)
        conn.row_factory = sqlite3.Row
        return conn
    
    @staticmethod
    def create_table():
        """创建商品表"""
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code VARCHAR(50) UNIQUE NOT NULL,
                name VARCHAR(100) NOT NULL,
                description TEXT,
                price DECIMAL(10, 2) NOT NULL,
                stock INTEGER DEFAULT 0,
                category VARCHAR(50),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                is_active INTEGER DEFAULT 1
            )
        ''')
        
        conn.commit()
        conn.close()
    
    @staticmethod
    def create(code: str, name: str, description: str = '', price: float = 0, 
               stock: int = 0, category: str = '') -> Optional[Dict[str, Any]]:
        """创建新商品"""
        conn = ProductModel.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO products (code, name, description, price, stock, category, created_at, is_active)
                VALUES (?, ?, ?, ?, ?, ?, datetime('now'), 1)
            ''', (code, name, description, price, stock, category))
            conn.commit()
            
            product_id = cursor.lastrowid
            cursor.execute('SELECT * FROM products WHERE id = ?', (product_id,))
            row = cursor.fetchone()
            return dict(row) if row else None
        except sqlite3.IntegrityError:
            return None
        finally:
            conn.close()
    
    @staticmethod
    def get_all() -> List[Dict[str, Any]]:
        """获取所有活跃商品"""
        conn = ProductModel.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM products WHERE is_active = 1')
        products = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return products
    
    @staticmethod
    def get_by_id(product_id: int) -> Optional[Dict[str, Any]]:
        """根据ID获取商品"""
        conn = ProductModel.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM products WHERE id = ? AND is_active = 1', (product_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    @staticmethod
    def get_by_code(code: str) -> Optional[Dict[str, Any]]:
        """根据商品编码获取商品"""
        conn = ProductModel.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM products WHERE code = ? AND is_active = 1', (code,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    @staticmethod
    def update(product_id: int, **kwargs) -> Optional[Dict[str, Any]]:
        """更新商品信息"""
        if not kwargs:
            return None
        
        # 移除不允许更新的字段
        kwargs.pop('id', None)
        kwargs.pop('code', None)  # code 不允许更新，通过 get_by_code 查询
        kwargs.pop('created_at', None)
        kwargs.pop('updated_at', None)
        kwargs.pop('is_active', None)
        
        if not kwargs:
            return None
        
        # 构建更新语句
        set_clause = ', '.join([f'{key} = ?' for key in kwargs.keys()])
        values = list(kwargs.values())
        values.append(product_id)
        
        conn = ProductModel.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(f'''
                UPDATE products 
                SET {set_clause}, updated_at = datetime('now')
                WHERE id = ?
            ''', values)
            conn.commit()
            
            if cursor.rowcount > 0:
                cursor.execute('SELECT * FROM products WHERE id = ?', (product_id,))
                row = cursor.fetchone()
                return dict(row) if row else None
            return None
        finally:
            conn.close()
    
    @staticmethod
    def delete(product_id: int) -> bool:
        """软删除商品"""
        conn = ProductModel.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('UPDATE products SET is_active = 0, updated_at = datetime("now") WHERE id = ?', (product_id,))
        conn.commit()
        
        success = cursor.rowcount > 0
        conn.close()
        return success
    
    @staticmethod
    def exists_by_code(code: str, exclude_id: int = None) -> bool:
        """检查商品编码是否存在（用于更新时排除自身）"""
        conn = ProductModel.get_connection()
        cursor = conn.cursor()
        
        if exclude_id:
            cursor.execute('SELECT COUNT(*) FROM products WHERE code = ? AND id != ? AND is_active = 1', 
                          (code, exclude_id))
        else:
            cursor.execute('SELECT COUNT(*) FROM products WHERE code = ? AND is_active = 1', (code,))
        
        count = cursor.fetchone()[0]
        conn.close()
        return count > 0