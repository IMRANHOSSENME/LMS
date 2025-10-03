from books.models import Book, Category, Author
from rest_framework import serializers

class BookSerializer(serializers.ModelSerializer):
    category_name = serializers.ReadOnlyField(source='category.name')
    author_name = serializers.ReadOnlyField(source='author.name')

    class Meta:
        model = Book
        fields = (
            'title', 'author_name', 'isbn', 'category_name',
            'published_date', 'available_copies', 'description'
        )
        read_only_fields = ('id',)

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('name', 'description')
        read_only_fields = ('id',)

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ('name', 'bio', 'birth_date')
        read_only_fields = ('id',)