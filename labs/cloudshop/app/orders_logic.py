from http_common import VERSION, INSTANCE

def calculate(product, quantity):
    if type(quantity) is not int or not 1 <= quantity <= 10:
        return 400, {"error":"Quantité entière entre 1 et 10 requise"}
    if not isinstance(product, dict) or not isinstance(product.get("id"), str) or type(product.get("price_cents")) is not int or product["price_cents"] < 0:
        return 400, {"error":"Produit normalisé invalide"}
    message = "Commande simulée acceptée"
    if VERSION == "1.1":
        message += " — Merci pour votre commande"
    return 200, {"product_id":product["id"],"quantity":quantity,
        "total_cents":product["price_cents"]*quantity,"order_version":VERSION,
        "order_instance":INSTANCE,"message":message}
