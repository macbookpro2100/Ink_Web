# Ink 项目 - 模块化结构说明

## 项目结构

```
Ink/
├── app.py                      # Flask 应用主入口
├── requirements.txt            # Python 依赖
├── ros2_bridge.py             # ROS2 桥接服务
├── database/                  # 数据库模块
│   └── __init__.py            # 数据库初始化
├── models/                    # 数据模型层
│   ├── __init__.py
│   ├── product.py             # 商品数据模型
│   └── user.py                # 用户数据模型
├── routes/                    # 路由层
│   ├── __init__.py
│   ├── register.py            # 路由注册
│   ├── auth.py                # 认证路由
│   ├── user.py                # 用户路由
│   └── product.py             # 商品路由
└── templates/                 # HTML 模板
    └── index.html
```

## 模块说明

### 1. 数据库模块 (`database/`)
- 负责数据库初始化和表创建
- 提供统一的数据库连接管理

### 2. 数据模型层 (`models/`)
- `product.py`: 商品相关的数据库操作
  - `create()`: 创建商品
  - `get_all()`: 获取所有商品
  - `get_by_id()`: 根据 ID 获取商品
  - `get_by_code()`: 根据编码获取商品
  - `update()`: 更新商品
  - `delete()`: 软删除商品
  - `exists_by_code()`: 检查编码是否存在

- `user.py`: 用户相关的数据库操作
  - `create()`: 创建用户
  - `get_all()`: 获取所有用户
  - `get_by_id()`: 根据 ID 获取用户
  - `get_by_username()`: 根据用户名获取用户
  - `update()`: 更新用户
  - `delete()`: 软删除用户

### 3. 路由层 (`routes/`)
- `auth.py`: 认证相关路由
  - `POST /api/auth/login`: 用户登录

- `user.py`: 用户相关路由
  - `GET /api/user/info`: 获取用户信息

- `product.py`: 商品相关路由
  - `GET /api/products`: 获取所有商品
  - `POST /api/products`: 创建商品（**需要商品编码**）
  - `GET /api/products/<id>`: 获取单个商品
  - `PUT /api/products/<id>`: 更新商品（**需要商品编码**）
  - `DELETE /api/products/<id>`: 删除商品

- `register.py`: 路由注册器
  - 统一注册所有路由到 Flask 应用

## API 路由列表

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | /api/auth/login | 用户登录 |
| GET | /api/user/info | 获取用户信息 |
| GET | /api/products | 获取所有商品 |
| POST | /api/products | 创建商品（需要商品编码） |
| GET | /api/products/<id> | 获取单个商品 |
| PUT | /api/products/<id> | 更新商品（需要商品编码） |
| DELETE | /api/products/<id> | 删除商品 |

## API 规范

### 商品编码要求

**创建商品**和**更新商品**时，必须提供 `code` 字段（商品编码）：

```json
// 创建商品
POST /api/products
{
    "code": "PROD001",
    "name": "商品名称",
    "description": "商品描述",
    "price": 99.99,
    "stock": 100,
    "category": "分类"
}

// 更新商品
PUT /api/products/1
{
    "code": "PROD001",
    "name": "更新后的名称",
    "price": 199.99
}
```

### 响应格式

```json
{
    "code": 200,
    "msg": "操作成功",
    "data": { ... }
}
```

## 启动服务

```bash
# 启动 Flask 应用
python app.py

# 启动 ROS2 桥接服务
python ros2_bridge.py
```

## 访问地址

- Flask API: `http://localhost:5000`
- 前端页面: `http://localhost:5000` (由 art-design-pro 提供)
- WebSocket: `ws://localhost:5000`
