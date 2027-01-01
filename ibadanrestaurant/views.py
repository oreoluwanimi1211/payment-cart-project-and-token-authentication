from django.shortcuts import render
from .serializers import ProductSerializers, OrderSerializers
from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Product, Order
from rest_framework import status
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.permissions import IsAuthenticated, IsAdminUser, IsAuthenticatedOrReadOnly
from rest_framework import permissions

class CreateAndListAPIProducts(ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Product.objects.all()
    serializer_class=ProductSerializers

class ProductDetailView(RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    queryset = Product.objects.all()
    serializer_class=ProductSerializers
    lookup_field = 'slug'
   



# class ProductDetailAPIView(APIView):
#     def get(self,request):
#         products = Product.objects.all()
#         serializer =ProductSerializers(products, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)

# class ListSingleProductAPIView(APIView):
#     def get(self, request, slug):
#         single_product = get_object_or_404(Product, slug=slug)
#         serializer = ProductSerializers(single_product)
#         return Response(serializer.data, status=status.HTTP_200_OK)

# class CreateNewProductAPIView(APIView):
#     def post(self, request):
#         create_new_product = ProductSerializers(data=request.data)
#         if create_new_product.is_valid(raise_exception=True):
#             create_new_product.save()
#             return Response(create_new_product.data, status=status.HTTP_201_CREATED)
#         else:
#             return Response(status=status.HTTP_203_NON_AUTHORITATIVE_INFORMATION)

# class DeleteProductAPIView(APIView):
#     def delete(self, request, slug):
#         delete_product = Product.objects.get(slug=slug)
#         delete_product.delete()
#         return Response("Product has been delete successfully", status=status.HTTP_204_NO_CONTENT)

# class UpdateProductAPIView(APIView):
#     def put(self, request, slug):
#         update_product = get_object_or_404(Product, slug=slug)
#         serializer = ProductSerializers(update_product, data=request.data, partial=True)
#         if serializer.is_valid(raise_exception=True):
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_202_ACCEPTED)

'''
Order class 

'''
class OrderCreateAPIView(APIView):
    # permission_classes = [IsAuthenticated]
    permission_classes = [IsAdminUser]

    def post(self, request):
        serializer = OrderSerializers(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
        # if serializer.is_valid():
        #     serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class OrderDetailAPIView(APIView):
    def get_object(self, order_id):
        return get_object_or_404(Order, order_id=order_id)

    def get(self, request, order_id):
        order = self.get_object(order_id)
        serializer = OrderSerializers(order)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, order_id):
        order = self.get_object(order_id)
        serializer = OrderSerializers(order, data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, order_id):
        order = self.get-object(order_id)
        serializer = OrderSerializers(order, data=request.data, partial=True)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, order_id):
        order = self.get_object(order_id)
        order.delete()
        return Response("successfully deleted", status=status.HTTP_204_NO_CONTENT)
