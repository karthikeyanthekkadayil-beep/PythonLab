class Publisher:
    def __init__(self, publisher_id, publisher_name):
        self.publisher_id = publisher_id
        self.publisher_name = publisher_name

    def display(self):
        print("Publisher ID   :", self.publisher_id)
        print("Publisher Name :", self.publisher_name)


class Book(Publisher):
    def __init__(self, publisher_id, publisher_name, title, author):
        Publisher.__init__(self, publisher_id, publisher_name)  
        self.title = title
        self.author = author

    def display(self):  
        Publisher.display(self)
        print("Title          :", self.title)
        print("Author         :", self.author)


class Python(Book):
    def __init__(self, publisher_id, publisher_name, title, author, price, no_of_pages):
        Book.__init__(self, publisher_id, publisher_name, title, author)
        self.price = price
        self.no_of_pages = no_of_pages

    def display(self): 
        Book.display(self)
        print("Price          :", self.price)
        print("No. of pages   :", self.no_of_pages)

book = Python(101, " Bloomsbury Publishing", "Harry potter", "JK Rowling", 499.0, 233)
book.display()
