from django.shortcuts import render
from django.db.models import Prefetch
from django.core.cache import cache

# Create your views here.

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from apps.settings.models import Book
from apps.settings.serializers import BookSerializer

class StatusAPIView(APIView):
    def get(self, request, *args, **kwargs):
        return Response(
            {
                "status": "ok",
                "service": "library",
                "version": "1.0",
            },
            status=status.HTTP_200_OK
        )

class BookListAPIView(APIView):
    def retrieve(self, request, *args, **kwargs):
        books = Book.objects.select_related('author').all()
        serializer = BookSerializer(books, many=True)
        cache.set("books", serializer.data, timeout=60)
        return Response(serializer.data)
    
    def get(self, request, *args, **kwargs):
        cached_books = cache.get("books")
        if cached_books:
            return Response(cached_books)
        return self.retrieve(request, *args, **kwargs)
    

from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView
)
from .models import Author
from .serializers import AuthorSerializer


class AuthorListCreateAPIView(ListCreateAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer


class AuthorDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer

class AuthorBooksAPIView(ListCreateAPIView):
    serializer_class = BookSerializer

    def get_queryset(self):
        author_id = self.kwargs['author_id']
        return Book.objects.filter(author_id=author_id)\
            .select_related('author')
   

