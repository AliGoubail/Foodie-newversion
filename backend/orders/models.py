from django.db import models
from django.contrib.auth.models import User
from menu.models import MenuItem


class Order(models.Model):
    STATUS_CHOICES = [
        ('pending',    'Pending'),
        ('confirmed',  'Confirmed'),
        ('preparing',  'Preparing'),
        ('on_the_way', 'On the Way'),
        ('delivered',  'Delivered'),
        ('cancelled',  'Cancelled'),
    ]
    user        = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    status      = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    address     = models.TextField()
    phone       = models.CharField(max_length=30)
    notes       = models.TextField(blank=True)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'Order #{self.id} — {self.user.username} — {self.status}'

    def calculate_total(self):
        self.total_price = sum(i.subtotal for i in self.items.all())
        self.save()


class OrderItem(models.Model):
    order     = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    menu_item = models.ForeignKey(MenuItem, on_delete=models.PROTECT)
    quantity  = models.PositiveIntegerField()
    price     = models.DecimalField(max_digits=8, decimal_places=2)

    @property
    def subtotal(self):
        return self.price * self.quantity
