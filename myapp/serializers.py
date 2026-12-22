from rest_framework import serializers
from .models import Category,Food

class CategorySerializer(serializers.modelSerializer):
    class meta:
        model=Category
        fields=['category_name']

class FoodSerializers(serializers.modelSerializers):
    class meta:
        model=Food
        fields=['food_name','food_price','food_img','category']