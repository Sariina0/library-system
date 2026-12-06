from utils import validate_price
    

class Book:
    def __init__(self,title, author,price):
        self.data = {
            "title" : title,
            "author" : author,
            "price" : validate_price(price),
            }
        
    def __str__(self):
        title = self.data["title"]
        author = self.data["author"]
        price = self.data["price"]
        return f"'{title}' by {author} , price: {price} "
    
    def __len__(self):
        return len(self.data["title"])
    
    
    def __float__(self):
        return float(self.data["price"])
    
    
    def apply_discount(self, percent):
        if not 0 <= percent <= 100:
            raise ValueError("Discount must be between 0 and 100.")
        self.data["price"] *= 1 - percent / 100
        
    def __eq__(self, other):
        if not isinstance(other, Book):
            return NotImplemented
        return self._identity() == other ._identity()

    
    def __hash__(self):
        return hash(self._identity())
    
    def _identity(self):
        return(self.data["title"], self.data["author"])
    
    
    def repr(self):
        return f"Book({self.data!r})"

    def to_dict(self):
        return dict(self.data)

    @classmethod
    def from_dict(cls, data):
        return cls(data["title"], data["author"], data["price"])
 

def show_book_info(book):
    print(book)
    print(f"Title length: {len(book)}")
    print(f"Price as number: {float(book)}")


def read_price():
    while True:
        text = input("Price: ")
        try:
            return validate_price(float(text))
        except ValueError:
            print("Please enter a valid non-negative number.")


def read_book():
    title = input("Title: ")
    author = input("Author: ")
    price = read_price()
    return Book(title, author, price)


def main():
    first_book = read_book()
    show_book_info(first_book)

    first_book.apply_discount(10)
    print("After 10% discount:")
    show_book_info(first_book)
    

    print("Enter a second book to compare:")
    second_book = read_book()
    print(f"Same book? {first_book == second_book}")


class User:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = {}
        
        
    def __len__(self):
        return len (self.borrowed_books)
    
    def borrow(self, book_id, book):
        if book_id in self.borrowed_books:
            raise ValueError("You have already borrowed this book")
        self.borrowed_books[book_id] = book
        
        
    def give_back(self, book_id):
        if book_id not in self.borrowed_books:
            raise ValueError("This book is not in your borrowed list ")
        return self.borrowed_books.pop(book_id)
    
if __name__ == "__main__":
    main()
  
   
   
