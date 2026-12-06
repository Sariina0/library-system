from utils import total_price, validate_price
from library import Library
from models import Book, User
from search import SearchEngine


def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number")


def read_id():
    while True:
        text = input("Book id: ").strip()
        if text.isdigit():
            return int(text)
        print("Please enter a valid id")


def read_price():
    while True:
        try:
            return validate_price(read_number("Price: "))
        except ValueError as error:
            print(error)


def read_book():
    title = input("Title: ")
    author = input("Author: ")
    price = read_price()
    return Book(title, author, price)


def add_book(context):
    book_id = context["library"].add_book(read_book())
    print(f"Book added with id {book_id}.")


def remove_book(context):
    book = context["library"].remove_book(read_id())
    print(f"Removed: {book}")


def show_books(context):
    context["library"].show_books()


def search_books(context):
    results = context["search"](input("Keyword: "))
    if not results:
        print("No books found.")
        for book_id, book in results.items():
            print(f"[{book_id}] {book}")


def apply_discount(context):
    book_id = read_id()
    book = context["library"].books.get(book_id)
    if book is None:
        raise ValueError("No book with this id.")
    book.apply_discount(read_number("Discount percent: "))
    print(f"Updated: {book}")


def borrow_book(context):
    context["library"].lend_book(context["user"], read_id())
    print("Book borrowed.")


def return_book(context):
    context["library"].receive_book(context["user"], read_id())
    print("Book returned.")


def show_my_books(context):
    user = context["user"]
    print(f"{user.name} has {len(user)} book(s).")
    for book_id, book in user.borrowed_books.items():
        print(f"[{book_id}] {book}")
        if user.borrowed_books:
            total = total_price(*user.borrowed_books.values())
            print(f"Total price: {total:,.0f}")

def find_book(context):
    book = context["library"].books.get(read_id())
    if book is None:
        raise ValueError("No book with this id.")
    return book


def compare_books(context):
    first_book = find_book(context)
    second_book = find_book(context)
    print(f"Same book? {first_book == second_book}")


def show_title_length(context):
    book = find_book(context)
    print(f"Title length: {len(book)}")

MENU = {
    "1": ("Add book", add_book),
    "2": ("Remove book", remove_book),
    "3": ("Show books", show_books),
    "4": ("Search", search_books),
    "5": ("Apply discount", apply_discount),
    "6": ("Borrow a book", borrow_book),
    "7": ("Return a book", return_book),
    "8": ("My books", show_my_books),
    "9": ("Compare two books", compare_books),
    "10": ("Title length", show_title_length),
    "0": ("Exit", None),
}


def print_menu():
    print("\n--- University Library ---")
    for key, (label, _) in MENU.items():
        print(f"{key}. {label}")
        
        
def main():
    library = Library()
    context = {
        "library": library,
        "search": SearchEngine(library),
        "user": User(input("Your name: ").strip()),
        }
    while True:
        print_menu()
        choice = input("Choice: ").strip()
        if choice == "0":
            break
        if choice not in MENU:
            print("Invalid option.")
            continue
        try:
            MENU[choice][1](context)
        except ValueError as error:
            print(f"Error: {error}")
    print("Goodbye!")
            
if __name__ == "__main__":
    main()