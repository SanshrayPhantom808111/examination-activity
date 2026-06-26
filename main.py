class Book:
    def __init__(self,name,author,is_borrowed):
        self.name = name
        self.author = author
        self.is_borrowed = is_borrowed
        is_borrowed = False
    def borrowed(is_borrowed = True):
        print("Book",Book.name,"has been borrowed")
    def returned(is_borrowed = False):
        print("Book",Book.name,"has been returned")

book1 = Book("Harry Potter","JK Rowling",True)
book2 = Book("Percy Jackson","Rick Riordian",False)
book3 = Book("DanielX","James Patterson",False)
book4 = Book("Onepiece","Eichiro Oda",True)
print(book1.is_borrowed)
print(book2.is_borrowed)
print(book3.is_borrowed)
print(book4.is_borrowed)