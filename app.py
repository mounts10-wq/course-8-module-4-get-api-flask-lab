from flask import Flask, jsonify, request
from data import products

app = Flask(__name__)

# Homepage route that returns a welcome message
@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Welcome to the product catalog API"}), 200

# GET /products route that returns all products
# or filters by category if a query parameter is provided
@app.route("/products", methods=["GET"])
def get_products():
    category = request.args.get("category")

    if category:
        filtered_products = [
            product for product in products
            if product["category"].lower() == category.lower()
        ]
        return jsonify(filtered_products), 200

    return jsonify(products), 200

# GET /products/<id> route that returns a specific product by ID
# or a 404 error if the product does not exist
@app.route("/products/<int:id>", methods=["GET"])
def get_product_by_id(id):
    product = next((product for product in products if product["id"] == id), None)

    if product:
        return jsonify(product), 200

    return jsonify({"error": "Product not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)