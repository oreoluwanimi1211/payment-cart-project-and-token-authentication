from django.urls import path
from .views import InitiateOrderPaymentView, VerifyPaymentView

urlpatterns =[
    path("<str:order_id>/pay/", InitiateOrderPaymentView.as_view(), name="initialize-payment"),
    path("<str:order_id>/<str:ref>/verify/", VerifyPaymentView.as_view(), name="verify-payment")

]