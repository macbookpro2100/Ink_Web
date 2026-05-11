# -*- coding: utf-8 -*-
"""数据库初始化模块"""
import sqlite3
import logging
import os

# 获取项目根目录
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATABASE = os.path.join(BASE_DIR, 'database', 'ink.db')

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def init_db():
    """初始化数据库 - 创建用户和商品表"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # 创建用户表（包含 roles 和 buttons 字段）
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username VARCHAR(50) UNIQUE NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            password_hash VARCHAR(255) NOT NULL,
            roles TEXT DEFAULT '["admin"]',
            buttons TEXT DEFAULT '["B_CODE1", "B_CODE2", "B_CODE3"]',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            is_active INTEGER DEFAULT 1
        )
    ''')
    
    # 创建商品表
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
    
    # 插入默认用户（Super）- 如果不存在
    cursor.execute('''
        INSERT OR IGNORE INTO users (username, email, password_hash, roles, buttons)
        VALUES ('Super', 'art.design@gmail.com', '240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a9', '["R_SUPER"]', '["B_CODE1", "B_CODE2", "B_CODE3"]')
    ''')
    
    # 插入默认用户（User）- 如果不存在
    cursor.execute('''
        INSERT OR IGNORE INTO users (username, email, password_hash, roles, buttons)
        VALUES ('User', 'user@ink.com', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', '["R_USER"]', '["B_CODE1", "B_CODE2", "B_CODE3"]')
    ''')
    
    conn.commit()
    conn.close()
    logger.info("✅ 数据库初始化完成")
