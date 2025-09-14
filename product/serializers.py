# serializers.py
from rest_framework import serializers
from .models import Product
from rest_framework.response import Response
from rest_framework import status


class ProductCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["title", "price", "descriptions"]

    def create(self, validated_data):
        request = self.context.get("request")
        if not request or not request.user.is_authenticated:
            raise serializers.ValidationError("Mahsulot yaratish uchun ro'yhatdan o'tishingiz kerak")
        product = Product.objects.create(owner=request.user, **validated_data)
        return product

class ProductListSerializer(serializers.ModelSerializer):
    owner_username = serializers.CharField(source='owner.username', read_only=True)

    class Meta:
        model = Product
        fields = ["id", "title", "price", "descriptions", "owner", "owner_username"]