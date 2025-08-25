from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet

from .serializers import BookSerializer
from .models import Book
from rest_framework import generics, status


# class BookListApiView(generics.ListAPIView):
#     queryset = Book.objects.all()
#     serializer_class = BookSerializer

class BookListApiView(APIView):
    def get(self, request):
        books = Book.objects.all()
        serializer_data = BookSerializer(books, many=True).data
        return Response(
            {
                'status': f"Returned {len(books)} books.",
                'books': serializer_data
            }
        )

# Function based view in DRF
@api_view(['GET'])
def book_list_view(request, *args, **kwargs):
    books = Book.objects.all()
    serializer = BookSerializer(books, many=True)
    return Response(serializer.data)


# class BookDetailAPIView(generics.RetrieveAPIView):
#     queryset = Book.objects.all()
#     serializer_class = BookSerializer

class BookDetailAPIView(APIView):
    def get(self, request, pk):
        try:
            book = Book.objects.get(pk=pk)
            serializer_data = BookSerializer(book).data
            return Response(
                {
                    'status': "Successfull",
                    'book': serializer_data
                }
            )
        except:
            return Response(
                {
                    'status': "Does not exists!",
                    'message': 'Book is not found!'
                },
                status=status.HTTP_404_NOT_FOUND,
            )


# class BookUpdateAPIView(generics.UpdateAPIView):
#     queryset = Book.objects.all()
#     serializer_class = BookSerializer

class BookUpdateAPIView(APIView):
    def put(self, request, pk):
        book = get_object_or_404(Book.objects.all(), pk=pk)
        data = request.data
        serializer = BookSerializer(book, data=data, partial=True)
        if serializer.is_valid(raise_exception=True):
            book_saved = serializer.save()
            return Response(
                {
                    'status': True,
                    'message': f"Book {book_saved} saved successfully!",
                }
            )

# class BookDeleteAPIView(generics.DestroyAPIView):
#     queryset = Book.objects.all()
#     serializer_class = BookSerializer

class BookDeleteAPIView(APIView):
    def delete(self, request, pk):
        try:
            book = get_object_or_404(Book, pk=pk)
            # book = Book.objects.get(pk=pk)
            book.delete()
            return Response(
                {
                    'status': True,
                    'message': 'Book was deleted.'
                }
            )
        except Exception:
            return Response(
                {
                    'status': False,
                    'message': 'Book was not found.'
                }
            )


# class BookCreateAPIView(generics.CreateAPIView):
#     queryset = Book.objects.all()
#     serializer_class = BookSerializer

class BookCreateAPIView(APIView):
    def post(self, request, *args, **kwargs):
        data = request.data
        serializer = BookSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            res_data = {
                'status': f"Books are saved to the database",
                'book': data,
            }
            return Response(res_data)
        else:
            return Response(
                {
                    'status': False,
                    'message': "Book is not valid"
                },
                status=status.HTTP_400_BAD_REQUEST,
            )


class BookListCreateAPIView(generics.ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class BookViewSet(ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
