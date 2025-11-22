from django.urls import path

from .views import AuthorListView, AuthorDetailView, BookListView, BookDetailView

urlpatterns = [
    path("/books/<uuid:book_uid>", BookDetailView.as_view(), name="book-detail"),
    path("/books", BookListView.as_view(), name="book-list"),
    path("/author/<uuid:author_uid>", AuthorDetailView.as_view(), name="author-detail"),
    path("/author", AuthorListView.as_view(), name="author-list"),
]
