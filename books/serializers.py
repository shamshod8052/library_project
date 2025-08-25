from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title', 'subtitle', 'content', 'author', 'isbn', 'price']

    def validate(self, data):
        title = data.get('title', None)
        author = data.get('author', None)

        if not title.isalpha():
            raise serializers.ValidationError(
                {
                    'status': False,
                    'message': "Kitobni sarlavhasi harflardan tashkil topgan bo'lishi kerak!",
                }
            )

        if Book.objects.filter(title=title, author=author).exists():
            raise serializers.ValidationError(
                {
                    'status': False,
                    'message': "Bunday sarlavha va muallif nomidagi kitob allaqachon mavjud!"
                }
            )

        return data

    def validate_price(self, price):
        if not 0 < int(price) < 1000000:
            raise serializers.ValidationError(
                {
                    'status': False,
                    'message': f"0 < {price} < 1000000 ga to'g'ri kelmayapti",
                }
            )
