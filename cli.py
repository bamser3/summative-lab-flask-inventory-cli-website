import requests
import json

base = "http://127.0.0.1:5000/inventory"

def view_inventory():
    response = requests.get(base)
    for item in response.json():
        print(item)

def add_inventory():
    name = input("Product name: ")
    brand = input("Brand: ")
    price = float(input("Price: "))
    stock = int(input("Stock: "))
    data = {"product_name": name, "brand": brand, "price": price, "stock": stock}
    response = requests.post(base, json=data)
    print(response.json())

def update_inventory():
    item_id = int(input("Item ID to update: "))
    field = input("Field to update (product_name, brand, price, stock): ")
    value = input("New value: ")
    if field in ["price", "stock"]:
        value = float(value) if field == "price" else int(value)
    response = requests.patch(f"{base}/{item_id}", json={field: value})
    print(response.json())

def delete_inventory():
    item_id = int(input("Item ID to delete: "))
    response = requests.delete(f"{base}/{item_id}")
    print(response.json())

def main():
    while True:
        print("\n1. View inventory\n2. Add item\n3. Update item\n4. Delete item\n5. Exit")
        choice = input("Select: ")
        if choice == "1":
            view_inventory()
        elif choice == "2":
            add_inventory()
        elif choice == "3":
            update_inventory()
        elif choice == "4":
            delete_inventory()
        elif choice == "5":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()