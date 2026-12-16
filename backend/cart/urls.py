from django.urls import path
from .views import CartView, AddToCartView, UpdateCartItemView, ClearCartView
urlpatterns = [
    path('', CartView.as_view()),
    path('add/', AddToCartView.as_view()),
    path('item/<int:item_id>/', UpdateCartItemView.as_view()),
    path('clear/', ClearCartView.as_view()),
]
