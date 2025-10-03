from django.urls import path, include
from api.views import APIView
from rest_framework.routers import DefaultRouter
from rest_framework_nested import routers
from books.views import BookViewSet, CategoryViewSet, AuthorViewSet
from borrow.views import borrow_book, return_book, BorrowViewSet

router = DefaultRouter()
router.register('books', BookViewSet, basename='book')
router.register('categories', CategoryViewSet, basename='category')
router.register('authors', AuthorViewSet, basename='author')
router.register('borrows', BorrowViewSet, basename='borrow')

# Nested routers for related resources
book_router = routers.NestedDefaultRouter(router, 'books', lookup='book')
author_router = routers.NestedDefaultRouter(router, 'authors', lookup='author')
category_router = routers.NestedDefaultRouter(router, 'categories', lookup='category')

urlpatterns = [
    path('', include(router.urls)),
    path('', include(book_router.urls)),
    path('', include(author_router.urls)),
    path('', include(category_router.urls)),
    # Fixed borrow/return URLs - should be nested under books or borrows
    path('books/<int:book_id>/borrow/', borrow_book, name='borrow-book'),
    path('borrows/<int:borrow_id>/return/', return_book, name='return-book'),
    path('api/', APIView.as_view(), name='api'),
]
