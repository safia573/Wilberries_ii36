from django.urls import path, include
from rest_framework import routers
from .views import (
    UserProfileViewSet, CategoryViewSet, SubCategoryViewSet,
    ProductViewSet, ProductImageViewSet, ReviewViewSet, ProductListAPIView, ProductDetailAPIView, CategoryDetailAPIView
)

router = routers.DefaultRouter()
router.register(r'user', UserProfileViewSet)
router.register(r'category', CategoryViewSet)
router.register(r'sub_category', SubCategoryViewSet)
router.register(r'product', ProductViewSet)
router.register(r'product_image', ProductImageViewSet)
router.register(r'review', ReviewViewSet)

urlpatterns = [
    path('products',ProductListAPIView.as_view(),name='product_list'),
    path('products/<int:pk>/', ProductDetailAPIView.as_view(), name='product_detail'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('', include(router.urls)),
]