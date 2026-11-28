from django_filters import FilterSet
from .models import Product


class ProductFilter(FilterSet):
    class Meta:
        model = Product
        fields = {
            'subCategory': ['exact'],
            'Product_type': ['exact'],
            'price': ['gt', 'lt']
        }
