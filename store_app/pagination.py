from rest_framework.pagination import PageNumberPagination


class CategoryPagination(PageNumberPagination):
    page_size = 4


class SubCategoryPagination(PageNumberPagination):
    page_size = 6


class ProductPagination(PageNumberPagination):
    page_size = 5