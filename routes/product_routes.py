from flask import Blueprint

from controllers.product_controller import *

product = Blueprint('product', __name__)

@product.route('/product', methods=["POST"])
def create_product_route():
    return create_product()

@product.route('/product/<product_id>', methods=["GET"])
def read_product_by_id_route(product_id):
    return read_product_by_id(product_id)

@product.route('/products', methods=["GET"])
def read_all_products_route():
    return read_all_products()

@product.route('/products/active', methods=["GET"])
def read_all_active_products_route():
    return read_all_active_products()

@product.route('/product/<product_id>', methods=["PUT"])
def update_product_route(product_id):
    return update_product(product_id)

@product.route('/product/delete/<product_id>', methods=["DELETE"])
def delete_product_route(product_id):
    return delete_product(product_id)