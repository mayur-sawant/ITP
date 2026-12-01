from django.contrib import messages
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

def remove(request):
    return render(request, 'book/remove.html')