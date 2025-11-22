from rest_framework import serializers

from .models import Book, Author


class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ["uid", "name", "bio"]


class BookSerializer(serializers.ModelSerializer):
    author = serializers.SlugRelatedField(
        slug_field="uid", queryset=Author.objects.all()
    )

    class Meta:
        model = Book
        fields = [
            "uid",
            "title",
            "published_date",
            "genre",
            "author",
        ]

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["author"] = AuthorSerializer(instance.author).data
        return rep

    def create(self, validated_data):
        author = validated_data.pop("author")
        book = Book(author=author, **validated_data)
        book.save()
        return book
