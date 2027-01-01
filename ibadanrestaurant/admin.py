from django.contrib import admin
from .models import Product, Order, OrderItem, Category
# Register your models here.

admin.site.register([Category ,Product, Order, OrderItem])