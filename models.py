inventory = [
    {"id": 1, "product_name": "Organic Almond Milk", "brand": "Silk", "price": 5.99, "stock": 10},
    {"id": 2, "product_name": "Canned Tuna", "brand": "Bumble Bee", "price": 2.99, "stock": 20},
]

def next_id():
    """Return the next available ID"""
    return max((item["id"] for item in inventory), default=0) + 1

def find_item(item_id):
    """Find a single item by ID"""
    return next((i for i in inventory if i["id"] == item_id), None)