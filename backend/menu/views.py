from rest_framework import viewsets, filters
from rest_framework.permissions import AllowAny
from .models import Category, MenuItem
from .serializers import CategorySerializer, MenuItemSerializer


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]
    authentication_classes = []  # no auth check — fully public

    def get_queryset(self):
        return Category.objects.all()


class MenuItemViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = MenuItemSerializer
    permission_classes = [AllowAny]
    authentication_classes = []  # no auth check — fully public
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'description', 'category__name']

    def get_queryset(self):
        qs = MenuItem.objects.filter(is_available=True).select_related('category')
        category = self.request.query_params.get('category')
        slug = self.request.query_params.get('slug')
        if category:
            qs = qs.filter(category__id=category)
        if slug:
            qs = qs.filter(category__slug=slug)
        return qs
