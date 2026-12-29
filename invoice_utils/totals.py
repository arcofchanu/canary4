
def total(items, tax_rate=0.0):
    """Sum price * qty for each line, then apply tax_rate."""
    subtotal = sum(line["price"] * line["qty"] for line in items)
    return round(subtotal * (1 + tax_rate), 2)