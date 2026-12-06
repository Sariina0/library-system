class Library:
    def __init__(self):
        self.books = {}
        self.next_id = 1

    def __len__(self):
        return len(self.books)

    def add_book(self, book):
        book_id = self.next_id
        self.books[book_id] = book
        self.next_id += 1
        return book_id
    
    
    def remove_book(self,book_id):
      if book_id not in self.books:
        raise ValueError("No book with this id")
      return self.books.pop(book_id)

    def show_books(self):
        if not self.books:
            print("The library is empty")
        for book_id, book in self.books.items():
            print(f"[{book_id}] {book}")
            
    def lend_book(self, user, book_id):
        if book_id not in self.books:
            raise ValueError("No book with this id")
        user.borrow(book_id, self.books[book_id])
        del self.books[book_id]
        
        
    def receive_book(self, user, book_id):
        self.books[book_id] = user.give_back(book_id)
        
