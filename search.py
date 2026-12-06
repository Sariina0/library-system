class SearchEngine:
    def __init__(self,library):
        self.library = library
        
    def __call__(self, keyword):
        keyword = keyword.strip().lower()
        results = {}
        for book_id, book in self.library.books.items():
            title = book.data["title"].lower()
            if  keyword in title:
                results[book_id] = book
        return results        
        
        
