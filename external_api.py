import requests

def fetch_product(barcode=None, product_name=None):
    if not barcode and not product_name:
        return {
            "product_name": "Unknown Product",
            "brands": "",
            "ingredients_text": "",
        }

    try:
        if barcode:
            url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"
            response = requests.get(url, timeout=5)
            data = response.json()
            return data.get("product", {})
        else:
            return {"product_name": product_name, "brands": "", "ingredients_text": ""}
    except:
        return {"product_name": product_name or "Unknown Product", "brands": "", "ingredients_text": ""}