from django.db import models
from django_extensions.db.fields import AutoSlugField
import uuid
from django.contrib.auth.models import User
import secrets

class Category(models.Model):
    name = models.CharField(max_length=255)


    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'category'
        verbose_name_plural = 'categories'

class Product(models.Model):
    name = models.CharField(max_length=255)
    slug = AutoSlugField(populate_from=['name'])
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=9, decimal_places=2)
    image = models.ImageField(default='product.jpeg', upload_to='product_image')

    def __str__(self):
        return self.name

class Order(models.Model):
    order_id = models.UUIDField(default=uuid.uuid4, editable=False, max_length=36, unique=True)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    ref = models.CharField(max_length=200, blank=True, null=True)
    total = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        while not self.ref:
            ref = secrets.token_urlsafe(50)
            object_with_similar_ref = Order.objects.filter(ref=ref)
            if not object_with_similar_ref:
                self.ref = ref
        super().save(*args, **kwargs)

    @property
    def total_price(self):
        items = self.items.all()
        # total = sum(item.product.price * item.quantity for item in items)
        total = sum([item.quantity * item.product.price for item in items])
        return total

    def __str__(self):
        return (f"Order {self.order_id}")


class OrderItem(models.Model):
    order = models.ForeignKey('Order', related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveBigIntegerField(default=0)

    def __str__(self):
        return str(self.order.order_id)