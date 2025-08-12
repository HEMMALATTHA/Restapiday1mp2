from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from rest_framework import viewsets, filters
from .models import Book
from .serializers import BookSerializer

# DRF ViewSet
class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'genre']

# HTML View
def book_list(request):
    books = Book.objects.all()
    return render(request, 'books/book_list.html', {'books': books})
