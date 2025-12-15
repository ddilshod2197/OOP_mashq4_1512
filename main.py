class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def read(self):
        print("Kitob o‘qilyapti...")
        
            
        
book = Book("Python Asoslari", "John Doe", 300)
book.read()
