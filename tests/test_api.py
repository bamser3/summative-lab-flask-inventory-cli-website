import pytest
from flask import Flask, jsonify, request

inventory = [
    {"id": 1, "product_name": "Organic Almond Milk", "brand": "Silk", "price": 5.99, "stock": 10},
    {"id": 2, "product_name": "Canned Tuna", "brand": "Bumble Bee", "price": 2.99, "stock": 20},
]

app = Flask(__name__)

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

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_get_inventory(client):
    rv = client.get("/inventory")
    assert rv.status_code == 200
    assert isinstance(rv.get_json(), list)

def test_get_item(client):
    item_id = inventory[0]["id"]
    rv = client.get(f"/inventory/{item_id}")
    assert rv.status_code == 200
    data = rv.get_json()
    assert data["id"] == item_id

def test_get_item_not_found(client):
    rv = client.get("/inventory/9999")
    assert rv.status_code == 404
    assert "error" in rv.get_json()