from .models import (
    UserProfile, Category, SubCategory, Product, ProductImage, Review,Cart,CartItem)
from rest_framework import viewsets, generics
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .filters import ProductFilter
from .pagination import CategoryPagination,SubCategoryPagination, ProductPagination
from .serializers import (
    UserProfileSerializer, CategorySerializer,CategoryDetailSerializer,
    SubCategorySerializer, ProductSerializer, ProductImageSerializer, ReviewSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.response
)


class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    pagination_class = CategoryPagination


class SubCategoryViewSet(viewsets.ModelViewSet):
    queryset = SubCategory.objects.all()
    serializer_class = SubCategorySerializer
    pagination_class = SubCategoryPagination

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class ProductImageViewSet(viewsets.ModelViewSet):
    queryset = ProductImage.objects.all()
    serializer_class = ProductImageSerializer


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer


class ProductListAPIView(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = ProductFilter
    search_fields = ['article', 'product_name']
    ordering_fields = ['price', 'create_date']
    pagination_class = ProductPagination

class ProductDetailAPIView(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class CategoryDetailAPIView(generics.RetrieveAPIView):
     queryset = Category.objects.all()
     serializer_class = CategoryDetailSerializer


class ProductListView(generics.ListAPIView):
    serializer_class = ProductSerializer

    def get_queryset(self):
        return Product.objects.filter(owner=self.request.user)
    def get_queryset(self):
        return UserProfile.objects.filter(id=self.request.user.id)



class CartViewSet(viewsets.ReadOnlyModelViewSet):
serializer_class = CartSerializer
permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return Cart.objects.filter(user=self.request.user)

    def list(self, request, *args, **kwargs):
    Cart.objects.get_or_create(user=request.user)
        return super().list(request, *args, **kwargs)
class CartItemViewSet(viewsets.ModelViewSet):
serializer_class = CartItemSerializer
permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return CartItem.objects.filter(
        cart__user=self.request.user
    )

def perform_create(self, serializer):
    cart, created = Cart.objects.get_or_create(
        user=self.request.user
    )
    serializer.save(cart=cart)
