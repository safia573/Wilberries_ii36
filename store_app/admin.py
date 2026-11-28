from django.contrib import admin
from .models import UserProfile,Category,SubCategory, Product, ProductImage, Review

admin.site.register(UserProfile)
admin.site.register(Category)
admin.site.register(SubCategory)
admin.site.register(Product)
admin.site.register(ProductImage)
admin.site.register(Review)
