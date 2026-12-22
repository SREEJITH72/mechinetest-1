from rest_framework import serializers
from .models import Category,Food

class CategorySerializer(serializers.modelSerializer):
    class meta:
        model=Category
        fields=['category_name']