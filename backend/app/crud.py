def calculate_total(items):
    subtotal = sum(item["price"] * item["qty"] for item in items)
    tax = subtotal * 0.05
    return subtotal + tax