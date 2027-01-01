from django.shortcuts import render
import requests
from decouple import config
from .models import Payment
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny
from rest_framework import status
from ibadanrestaurant.models import Order
import requests


class InitiateOrderPaymentView(APIView):
    permission_classes  = [AllowAny]

    def get(self, request, order_id, **kwargs):
        # user=request.user
        current_order = Order.objects.get(order_id=order_id) # user=user
        url="https://api.paystack.co/transaction/initialize"
        authorization = f"Bearer {config('PAYSTACK_SECRET_KEY')}" # YOU CHANGED THIS from FORTY_FOUR_BUKAZ_PAYSTACK_SECRET_KEY TO LIVE_PAYSTACK_SECRET_KEY
        headers = {
            "Authorization": authorization,
            "Content-Type": "application/json"
        }
        total_amount = int(current_order.total_price)
        current_order.save()
                                                                 

        data = {
            "email": current_order.user.email,
            "amount": total_amount * 100,
        }
              
        response = requests.post(url, json=data, headers=headers)
        return Response(response.json())

    

class VerifyPaymentView(APIView):
    def get(self, request, ref, order_id, format=None, **kwargs):
        current_order = Order.objects.get(order_id=order_id)
      
        url= f"https://api.paystack.co/transaction/verify/{ref}"
        authorization = f"Bearer {config('PAYSTACK_SECRET_KEY')}" # you changed this from FORTY_FOUR_BUKAZ_PAYSTACK_SECRET_KEY to LIVE_PAYSTACK_SECRET_KEY 
        headers = {
            "Authorization": authorization,
            "Content-Type": "application/json"
        }
        response = requests.get(url, headers=headers)
        api_response = response.json()


        if api_response['status'] == True and api_response['data']['status'] == 'success':
            try:
                payment = Payment.objects.create(
                    order=current_order,
                    amount=current_order.total_price,
                    email=current_order.user,
                    ref=api_response['data']['reference'],
                    verified=True
                )

                current_order.paid = True
                current_order.ref = payment.ref
                current_order.save()

            except Exception as e:
                print("An exception occurred:", str(e))
                return Response({"Message": "Payment processing failed"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

            return Response({
                "Message": "Payment Received",
                "Success": "Vendor has accepted your order",
            })

        elif api_response['status'] == True and api_response['data']['status'] == 'pending':
            return Response({"Message": "Payment is currently pending"}, status=status.HTTP_200_OK)
        elif api_response['status'] == True and api_response['data']['status'] == 'reversed':
            return Response({"Message": "Payment failed, money will be reversed"}, status=status.HTTP_400_BAD_REQUEST)
        return Response({"Message": "Payment Verification Failed"}, status=status.HTTP_400_BAD_REQUEST)
    