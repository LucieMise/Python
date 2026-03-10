import logging

def process_orders(order):
    # Process orders
    total = sum(order["items"])

    tax = total * 0.16

    final_total = total + tax

    #save_to_database(final_total)

    print("Order saved!")

    return final_total


    # refactored code

def calculate_subtotal(items:list[float]) -> float:
    if not items:
        logging.warning("No items provided for subtotal calculation.")
        return 0.0
    return sum(items) 

def calculate_tax(subtotal: float, tax_rate: float = 0.16) -> float :
    return subtotal * tax_rate

def calculate_total(items: list[float], tax_rate: float = 0.16) -> float:
    subtotal = calculate_subtotal(items)
    tax = calculate_tax(subtotal, tax_rate)
    return subtotal + tax