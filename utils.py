def validate_price(price):
    if not isinstance(price,(int,float)):
        raise ValueError("Price must be a number")
    if price < 0:
        raise ValueError("price cannot be negative")
    return price

def total_price(*books):
    total = 0.0
    for book in books:
        total += float(book)
        return total
    
    