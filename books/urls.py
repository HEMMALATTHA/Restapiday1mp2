from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BookViewSet, book_list

router = DefaultRouter()
router.register(r'books', BookViewSet)

urlpatterns = [
    path('', book_list, name='book_list'),
    path('api/', include(router.urls)),
]
