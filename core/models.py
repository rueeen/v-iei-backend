from django.db import models

# Create your models here.
class Book:
    def __init__(self, isbn, title, year):
        self.isbn = isbn
        self.title = title
        self.year = year

class Library:
    def __init__(self):
        b1 = Book('a001', 'La llamada de Cthulhu', 1900)
        b2 = Book('a002', 'The lord of the ring', 1952)
        
        self.list_book = [b1, b2]
        
    def add_book(self, book):
        if(self.search_book(book.isbn)):
            return {'message': 'Libro ya existe'}
        
        self.list_book.append(book)
        return {'message': 'Libro agregado'}
    
    def search_book(self, isbn):
        for b in self.list_book:
            if b.isbn == isbn:
                return b
        return None
    
    def delete_book(self, isbn):
        book = self.search_book(isbn)
        if book is not None:
            self.list_book.remove(book)
            return {'message': 'Libro eliminado'}
        return {'errors': 'Libro no encontrado'}
        
    def update_book(self, isbn, title, year):
        book = self.search_book(isbn)
        if book is not None:
            book.title = title
            book.year = year
            return {'message': f'Se actualizo libro con ISBN {book.isbn}'}
        return {'errors': 'No se encontro libro a editar'}