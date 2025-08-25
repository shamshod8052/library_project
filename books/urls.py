from django.urls import path
from rest_framework.routers import SimpleRouter
from .views import BookListApiView, book_list_view, BookDetailAPIView, BookUpdateAPIView, BookDeleteAPIView, \
    BookCreateAPIView, BookListCreateAPIView, BookViewSet

router = SimpleRouter()
router.register('books', BookListApiView, basename='books')

urlpatterns = [
    path('', BookListApiView.as_view(), name='book_list'),
    path('ex/', book_list_view, name='book_list_with_func'),
    path('<int:pk>/', BookDetailAPIView.as_view(), name='book_detail'),
    path('<int:pk>/update/', BookUpdateAPIView.as_view(), name='book_update'),
    path('<int:pk>/delete/', BookDeleteAPIView.as_view(), name='book_delete'),
    path('create/', BookCreateAPIView.as_view(), name='book_create'),
    path('list-create/', BookListCreateAPIView.as_view(), name='book_list_create'),
]

# urlpatterns += router.urls
