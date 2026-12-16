from rest_framework import serializers
from .models import Order, OrderItem


class OrderItemSerializer(serializers.ModelSerializer):
    menu_item_name = serializers.CharField(source='menu_item.name', read_only=True)
    subtotal       = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = OrderItem
        fields = ['id', 'menu_item', 'menu_item_name', 'quantity', 'price', 'subtotal']


class OrderSerializer(serializers.ModelSerializer):
    items         = OrderItemSerializer(many=True, read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = Order
        fields = ['id', 'status', 'status_display', 'address', 'phone',
                  'notes', 'total_price', 'items', 'created_at', 'updated_at']


class PlaceOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['address', 'phone', 'notes']

    def create(self, validated_data):
        from cart.models import Cart
        user  = self.context['request'].user
        order = Order.objects.create(user=user, **validated_data)
        try:
            cart = Cart.objects.get(user=user)
            for cart_item in cart.cart_items.select_related('menu_item').all():
                OrderItem.objects.create(
                    order=order,
                    menu_item=cart_item.menu_item,
                    quantity=cart_item.quantity,
                    price=cart_item.menu_item.price,
                )
            order.calculate_total()
            cart.cart_items.all().delete()
        except Cart.DoesNotExist:
            pass
        return order
