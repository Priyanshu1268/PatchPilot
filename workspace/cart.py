
def add_to_cart(cart, product, quantity):
    if quantity < 0:
        return "Invalid quantity"

    cart.append({
        "product": product,
        "quantity": quantity
    })

    return "Product added successfully"


def calculate_total(price, quantity):
    return price + quantity
