def find_top_seller(products: dict, sales: dict) -> str:
    top_product = None
    max_revenue = float("-inf")

    for product, price in products.items():
        revenue = price * sales[product]
        if revenue > max_revenue:
            max_revenue = revenue
            top_product = product

    return top_product


print(
    find_top_seller(
        {"Olma": 5000, "Banan": 8000, "Uzum": 7000},
        {"Olma": 10, "Banan": 5, "Uzum": 8},
    )
)

