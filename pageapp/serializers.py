from rest_framework import serializers
from .models import Category, Mahsulot

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class MahsulotSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(), source='category', write_only=True
    )
    class Meta:
        model = Mahsulot
        fields = ['id', 'nomi', 'price', 'category', 'category_id']