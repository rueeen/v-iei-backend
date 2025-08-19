from django.shortcuts import render
from .models import Library, Book

library = Library()

# Create your views here.
def home(request):
    return render(request, 'core/base.html')

def book_list(request):
    context = {'books':library.list_book}
    return render(request, 'core/book_list.html', context)

def book_form(request):
    return render(request, 'core/book_form.html')

def book_create(request):
    isbn = request.POST.get('isbn')
    title = request.POST.get('title')
    year = request.POST.get('year')
    
    if isbn.strip() == '' or title.strip() == '' or year.strip() == '':
        context = {'errors': 'Campos vacios'}
        return render(request, 'core/book_create.html', context)
    
    book = Book(isbn, title, year)
    context = library.add_book(book)
    print(context)
    return render(request, 'core/book_create.html', context)

def confirm_delete(request):
    isbn = request.POST.get('isbn')
    return render(request, 'core/book_confirm_delete.html', {'isbn': isbn})

def delete_book(request):
    isbn = request.POST.get('isbn')
    
    if isbn.strip() == "":
        context = {'errors': 'Debe enviar isbn'}
        return render(request, 'core/book_delete.html', context)
    
    context = library.delete_book(isbn)
    return render(request, 'core/book_delete.html', context)
    
def edit_form(request, isbn):
    book = library.search_book(isbn)
    if book is not None:
        return render(request, 'core/book_edit_form.html', {'book': book})
    return render(request, 'core/book_edit_form.html', {'errors': 'No se encontro libro a editar.'})

def edit_book(request):
    isbn = request.POST.get('isbn')
    title = request.POST.get('title')
    year = request.POST.get('year')
    
    if isbn.strip() == '' or title.strip() == '' or year.strip() == '':
        context = {'errors': 'Campos vacios'}
        return render(request, 'core/book_create.html', context)

    context = library.update_book(isbn, title, year)
    
    return render(request, 'core/book_edit.html', context)