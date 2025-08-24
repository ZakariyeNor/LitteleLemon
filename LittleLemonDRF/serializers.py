from rest_framework import serializers
from .models import MenuItem, Category

import bleach


class CategorySerializer (serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id','title']
    
    def validate_title(self, value):
        return bleach.clean(value)

class MenuItemSerializer(serializers.ModelSerializer):
    category_id = serializers.IntegerField(write_only=True)
    category = CategorySerializer(read_only=True)
    class Meta:
        model = MenuItem
        fields = ['id','title','price','inventory','category','category_id']


    def validate_title(self, value):
        return bleach.clean(value)