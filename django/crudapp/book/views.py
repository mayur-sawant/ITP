from django.contrib import messages
from django.http import request
from django.shortcuts import redirect, render

from .models import book

# Create your views here.
def home(request):
    return render(request, 'book/home.html')

def add(request):
    if request.method == 'POST':
        book_name = request.POST.get('book_name')
        available = request.POST.get('available') == 'True'
        price = request.POST.get('price')
        author = request.POST.get('author')

        obj = book(
            book_name=book_name,
            available=available,
            price=price,
            author=author,
        )
        obj.save()
        messages.success(request, 'Book added successfully!')
        return redirect('home')


    else:
        return render(request, 'book/add.html')

def remove(request, bid=None):
    if request.method == 'POST':
        book_name = request.POST.get('book_name')
        target_bid = request.POST.get('bid')

        try:
            obj = book.objects.get(bid=target_bid) if target_bid else book.objects.get(book_name=book_name)
            obj.delete()
            messages.success(request, 'Book removed successfully!')
        except book.DoesNotExist:
            messages.error(request, 'Book not found!')

        return redirect('show')

    if bid is not None:
        try:
            obj = book.objects.get(bid=bid)
            obj.delete()
            messages.success(request, 'Book removed successfully!')
        except book.DoesNotExist:
            messages.error(request, 'Book not found!')
        return redirect('show')

    return render(request, 'book/remove.html')


def show(request):   
        books = book.objects.all()
        return render(request, 'book/show.html', {'books': books})


def edit(request, bid):
    try:
        obj = book.objects.get(bid=bid)
    except book.DoesNotExist:
        messages.error(request, 'Book not found!')
        return redirect('show')

    if request.method == 'POST':
        obj.book_name = request.POST.get('book_name')
        obj.available = request.POST.get('available') == 'True'
        obj.price = request.POST.get('price')
        obj.author = request.POST.get('author')
        obj.save()
        messages.success(request, 'Book updated successfully!')
        return redirect('show')

    return render(request, 'book/edit.html', {'book': obj})

