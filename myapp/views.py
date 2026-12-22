from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Category,Food
from .serializers import CategorySerializer,FoodSerializers
# Create your views here.

@api_view(['GET'])
def menu_fun(request):
    food_data=Food.objects.all()
    serializer_obj=FoodSerializers(food_data.data)
    food_json_data=serializer_obj.data
    return Response( food_json_data)
@api_view(['GET'])
def singel_food(request,id):
    food_data=Food.objects.get(id=id)
    serializer_obj=FoodSerializers(food_data.data)
    food_json_data=serializer_obj.data
    return Response( food_json_data)


