from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
# from .views import ProductDetailAPIView, ListSingleProductAPIView, CreateNewProductAPIView, DeleteProductAPIView, UpdateProductAPIView, OrderCreateAPIView, OrderDetailAPIView
from .views import CreateAndListAPIProducts, OrderCreateAPIView, OrderDetailAPIView, ProductDetailView

urlpatterns = [
    # path('products/',ProductDetailAPIView.as_view(), name='ProductDetailView'),
    # path('<slug:slug>/single/', ListSingleProductAPIView.as_view(), name='ListSingleProductApiView'),
    # path('create/', CreateNewProductAPIView.as_view(), name='CreateNewProductAPIView'),
    # path('<slug:slug>/update/', UpdateProductAPIView.as_view(), name='UpdateProductAPIView'),
    # path('<slug:slug>/delete/', DeleteProductAPIView.as_view(), name='DeleteProductAPIView'),
    path('products/', CreateAndListAPIProducts.as_view(), name='ProductView'),
    path('details/<slug:slug>/', ProductDetailView.as_view(), name='ProductDetailView'),

    # order api view urls
    path('orders/', OrderCreateAPIView.as_view(), name='createorders'),
    path('orders/<uuid:order_id>/', OrderDetailAPIView.as_view(), name='OrderDetailAPIView')
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
