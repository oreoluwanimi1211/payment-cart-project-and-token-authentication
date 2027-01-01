from rest_framework import serializers
from .models import Product, OrderItem, Order

class ProductSerializers(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['name', 'category', 'description', 'price', 'slug']

class OrderItemSerializers(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['product', 'quantity']

class OrderSerializers(serializers.ModelSerializer):
    items = OrderItemSerializers(many=True, read_only=False) # read only will make it updateable
    total_price = serializers.SerializerMethodField('get_total_price')

    class Meta:
        model = Order
        fields = ['order_id', 'created_at', 'items', 'total_price']

    def get_total_price(self, obj):
        return obj.total_price

    def create(self, validated_data):
        item_data = validated_data.pop("items")
        order = Order.objects.create(**validated_data)
        for item in item_data:
            OrderItem.objects.create(order=order, **item)
        return order