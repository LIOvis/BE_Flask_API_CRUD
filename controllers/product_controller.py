from flask import jsonify, request

from data import product_records


def create_product():
    data = request.form if request.form else request.get_json()
    product = {}
    product['product_id'] = data['product_id']
    product['product_name'] = data['product_name']
    product['description'] = data['description']
    product['price'] = data['price']
    product['active'] = data['active']
    product_records.append(product)
    return jsonify({"message": "product created successfully"}) , 201

def read_product_by_id(product_id):
    for product in product_records:
        if product['product_id'] == int(product_id):
            return jsonify({"message": "product found", "result": product}), 200
        
    return jsonify({"message": "product not found"}), 404

def read_all_products():
    if product_records != {}:
        return jsonify({"message": "product(s) found", "result(s)": product_records}), 200
    
    return jsonify({"message": "product(s) not found"}), 404

def read_all_active_products():
    active_products = []
    for product in product_records:
        if product['active'] != False:
            active_products.append(product)

    if active_products != []:
        return jsonify({"message": "product(s) found", "result(s)": active_products}), 200
    
    return jsonify({"message": "product(s) not found"}), 404

def update_product(product_id):
    for product in product_records:
        if product['product_id'] == int(product_id):  
            data = request.form if request.form else request.get_json()
            product['product_id'] = data['product_id']
            product['product_name'] = data['product_name']
            product['description'] = data['description']
            product['price'] = data['price']
            product['active'] = data['active']
            return jsonify({"message": "you have setup new value(s) for a record"}), 200
    
    return jsonify({"message": "product does not exist"}), 404

def delete_product(product_id):
    for product in product_records:
        if product['product_id'] == int(product_id):
            product_records.remove(product)
            return jsonify({"message": "you have deleted a record"}), 200
        
    return jsonify({"message": "product does not exist"}), 404