from rest_framework import serializers
from .models import (
    UserProfile, Category, SubCategory,
    Product, ProductImage, Review,
    Cart,CartItem
)

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'category_name', 'category_image']

class SubCategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = ['sub_category_name']

class SubCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = ['id','sub_category_name','category']



class CategoryDetailSerializer(serializers.ModelSerializer):
    sub_category = SubCategoryListSerializer(many=True, read_only=True)

    class Meta:
        model = Category
        fields = ['category_name', 'sub_category']


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['image']


class ProductSerializer(serializers.ModelSerializer):
    subcategory = serializers.PrimaryKeyRelatedField(source='SubCategory', read_only=True)
    photo_product = ProductImageSerializer(many=True, read_only=True)
    average_rating = serializers.SerializerMethodField()
    get_count_people = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = [
            'id',
            'product_name',
            'price',
            'subcategory',
            'photo_product',
            'average_rating',
            'get_count_people'
        ]


    def get_average_rating(self,obj):
        return obj.get_average_rating()

    def get_get_count_people(self, obj):
        return obj.get_count_people()

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'

class CartItemSerializer(serializers.ModelSerializer):
    item_total = serializers.SerializerMethodField()

    class Meta:
    model = CartItem
    fields = ['id', 'product', 'quantity', 'item_total']

    def get_item_total(self, obj):
        return obj.product.price * obj.quantity

class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(
        source='cartitem_set',
        many=True,
        read_only=True
    )
    total_price = serializers.SerializerMethodField()




    class Meta:
     model = Cart
     fields = ['id', 'user', 'items', 'total_price']
     read_only_fields = ['user']

    def get_total_price(self, obj):
         return sum(
        item.product.price * item.quantity
        for item in obj.cartitem_set.all()
    )