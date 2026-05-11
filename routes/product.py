# -*- coding: utf-8 -*-
"""商品路由模块"""
from flask import Blueprint, request, jsonify
from models.product import ProductModel

# 创建蓝图
product_bp = Blueprint('product', __name__, url_prefix='/api/products')


@product_bp.route('/', methods=['GET'])
def get_products():
    """获取所有商品"""
    products = ProductModel.get_all()
    return jsonify({'code': 200, 'data': products})


@product_bp.route('/', methods=['POST'])
def create_product():
    """创建新商品"""
    data = request.get_json() or {}
    
    code = data.get('code', '')
    name = data.get('name', '')
    description = data.get('description', '')
    price = data.get('price', 0)
    stock = data.get('stock', 0)
    category = data.get('category', '')
    
    if not code:
        return jsonify({'code': 400, 'msg': '商品编码不能为空'}), 400
    
    if not name:
        return jsonify({'code': 400, 'msg': '商品名称不能为空'}), 400
    
    if not price:
        return jsonify({'code': 400, 'msg': '商品价格不能为空'}), 400
    
    # 检查商品编码是否已存在
    if ProductModel.exists_by_code(code):
        return jsonify({'code': 400, 'msg': '商品编码已存在'}), 400
    
    product = ProductModel.create(code, name, description, price, stock, category)
    
    if product:
        return jsonify({'code': 200, 'msg': '创建成功', 'data': product})
    
    return jsonify({'code': 500, 'msg': '创建失败'}), 500


@product_bp.route('/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """获取单个商品"""
    product = ProductModel.get_by_id(product_id)
    
    if product:
        return jsonify({'code': 200, 'data': product})
    
    return jsonify({'code': 404, 'msg': '商品不存在'}), 404


@product_bp.route('/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    """更新商品"""
    data = request.get_json() or {}
    
    # 检查商品是否存在
    product = ProductModel.get_by_id(product_id)
    if not product:
        return jsonify({'code': 404, 'msg': '商品不存在'}), 404
    
    # 校验是否传入了商品编码
    if 'code' not in data:
        return jsonify({'code': 400, 'msg': '必须传入商品编码'}), 400
    
    # 检查商品编码是否已存在（排除当前商品）
    if ProductModel.exists_by_code(data['code'], exclude_id=product_id):
        return jsonify({'code': 400, 'msg': '商品编码已存在'}), 400
    
    # 更新商品信息
    product = ProductModel.update(product_id, **data)
    
    if product:
        return jsonify({'code': 200, 'msg': '更新成功', 'data': product})
    
    return jsonify({'code': 500, 'msg': '更新失败'}), 500


@product_bp.route('/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    """删除商品（软删除）"""
    # 检查商品是否存在
    product = ProductModel.get_by_id(product_id)
    if not product:
        return jsonify({'code': 404, 'msg': '商品不存在'}), 404
    
    # 软删除
    success = ProductModel.delete(product_id)
    
    if success:
        return jsonify({'code': 200, 'msg': '删除成功'})
    
    return jsonify({'code': 500, 'msg': '删除失败'}), 500
