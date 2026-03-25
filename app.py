from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

inventory = [
    {"id": 1, "product_name": "Organic Almond Milk", "brand": "Silk", "price": 5.99, "stock": 10},
    {"id": 2, "product_name": "Canned Tuna", "brand": "Bumble Bee", "price": 2.99, "stock": 20},
]

@app.route("/")
def index():
    return render_template("inventory/index.html", inventory=inventory)

@app.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        data = {
            "product_name": request.form.get("product_name"),
            "brand": request.form.get("brand", ""),
            "price": float(request.form.get("price", 0.0)),
            "stock": int(request.form.get("stock", 0))
        }
        new_id = max([item["id"] for item in inventory], default=0) + 1
        data["id"] = new_id
        inventory.append(data)
        return render_template("inventory/index.html", inventory=inventory)
    return render_template("inventory/create.html")

@app.route("/update/<int:item_id>", methods=["GET", "POST"])
def update(item_id):
    item = next((i for i in inventory if i["id"] == item_id), None)
    if not item:
        return "Item not found", 404
    if request.method == "POST":
        item["product_name"] = request.form.get("product_name", item["product_name"])
        item["brand"] = request.form.get("brand", item["brand"])
        item["price"] = float(request.form.get("price", item["price"]))
        item["stock"] = int(request.form.get("stock", item["stock"]))
        return render_template("inventory/index.html", inventory=inventory)
    return render_template("inventory/update.html", item=item)

def find_item(item_id):
    return next((item for item in inventory if item["id"] == item_id), None)

@app.route("/inventory", methods=["GET"])
def get_inventory():
    return jsonify(inventory), 200

@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_item(item_id):
    item = find_item(item_id)
    if not item:
        return jsonify({"error": "Item not found"}), 404
    return jsonify(item), 200

@app.route("/inventory", methods=["POST"])
def add_item():
    data = request.json
    if not data or "product_name" not in data:
        return jsonify({"error": "Invalid input"}), 400
    new_id = max([item["id"] for item in inventory], default=0) + 1
    new_item = {
        "id": new_id,
        "product_name": data.get("product_name"),
        "brand": data.get("brand", ""),
        "price": data.get("price", 0.0),
        "stock": data.get("stock", 0),
    }
    inventory.append(new_item)
    return jsonify(new_item), 201

@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_item(item_id):
    item = find_item(item_id)
    if not item:
        return jsonify({"error": "Item not found"}), 404
    data = request.json
    if not data:
        return jsonify({"error": "Invalid input"}), 400
    for field in ["product_name", "brand", "price", "stock"]:
        if field in data:
            item[field] = data[field]
    return jsonify(item), 200

@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    item = find_item(item_id)
    if not item:
        return jsonify({"error": "Item not found"}), 404
    inventory.remove(item)
    return jsonify({"message": f"Item {item_id} deleted"}), 200

if __name__ == "__main__":
    app.run(debug=True)