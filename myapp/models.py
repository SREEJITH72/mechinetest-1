from django.db import models

# Create your models here.
class Category(models.model):
    category_name=models.CharField(max_length=200)

class Food(models.model):
    food_name=models.CharField(max_length=200)
    food_price=models.CharField(max_length=200)
    food_img=models.ImageField(upload_to="food")
    category=models.ForeignKey(Category,on_delete=models.CASCADE)