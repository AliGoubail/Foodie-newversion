from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from .models import Cart, CartItem
from .serializers import CartSerializer, AddToCartSerializer, UpdateCartItemSerializer
from menu.models import MenuItem


def get_or_create_cart(user):
    cart, _ = Cart.objects.get_or_create(user=user)
    return cart


class CartView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        cart = get_or_create_cart(request.user)
        return Response(CartSerializer(cart).data)


class AddToCartView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        s = AddToCartSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        cart = get_or_create_cart(request.user)
        try:
            menu_item = MenuItem.objects.get(id=s.validated_data['menu_item_id'], is_available=True)
        except MenuItem.DoesNotExist:
            return Response({'error': 'Item not found.'}, status=404)

        cart_item, created = CartItem.objects.get_or_create(cart=cart, menu_item=menu_item)
        if not created:
            cart_item.quantity += s.validated_data['quantity']
        else:
            cart_item.quantity = s.validated_data['quantity']
        cart_item.save()
        return Response(CartSerializer(cart).data)


class UpdateCartItemView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def patch(self, request, item_id):
        s = UpdateCartItemSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        cart = get_or_create_cart(request.user)
        try:
            cart_item = CartItem.objects.get(id=item_id, cart=cart)
        except CartItem.DoesNotExist:
            return Response({'error': 'Not found.'}, status=404)

        qty = s.validated_data['quantity']
        if qty == 0:
            cart_item.delete()
        else:
            cart_item.quantity = qty
            cart_item.save()
        return Response(CartSerializer(cart).data)

    def delete(self, request, item_id):
        cart = get_or_create_cart(request.user)
        CartItem.objects.filter(id=item_id, cart=cart).delete()
        return Response(CartSerializer(cart).data)


class ClearCartView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def delete(self, request):
        cart = get_or_create_cart(request.user)
        cart.cart_items.all().delete()
        return Response(CartSerializer(cart).data)
