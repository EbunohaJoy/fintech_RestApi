from decimal import Decimal
from django.contrib.auth.models import User
from django.http import JsonResponse
from .models import Wallet
from django.shortcuts import render
from .serializer import RegisterSerializer, WalletSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import api_view, permission_classes

# Create your views here.


@api_view(["POST"])
def register_user(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "User registration is successfull"})
    return Response(serializer._errors,status=400)



@api_view(["GET"])
@permission_classes([IsAuthenticated])
def wallet_balance(request):
    wallet = request.user.wallet
    wallet.apply_daily_interest()
    serializer = WalletSerializer(wallet)
    return Response(serializer.data)
   
   
   
@api_view(["POST"])
@permission_classes([IsAuthenticated])
def deposit(request):
    amount = Decimal(request.data.get("amount", 0))
    wallet = request.user.wallet
    if amount > 0 :
        wallet.balance += amount
        wallet.save()
        return Response({"message": "Deposit successful"})
    return Response({"error": "Insufficient funds"}, status=400)



@api_view(["POST"])
@permission_classes([IsAuthenticated])
def withdraw(request):
    amount = Decimal(request.data.get("amount", 0))
    wallet = request.user.wallet
    if amount > 0 and wallet.balance >= amount:
        wallet.balance -= amount
        wallet.save()
        return Response({"message": "Withdrawal successful", "balance": wallet.balance})
    return Response({"error": "Insufficient balance"}, status=400)




@api_view(["POST"])
@permission_classes([IsAuthenticated])
def transfer(request):
    username = request.data.get("username")
    amount = Decimal(request.data.get("amount", 0))
    try:
        receiver = User.objects.get(username=username)
        sender_wallet = request.user.wallet
        receiver_wallet = receiver.wallet
        if amount > 0 and sender_wallet.balance >= amount:
            sender_wallet.balance -= amount
            receiver_wallet.balance += amount
            sender_wallet.save()
            receiver_wallet.save()
            return Response({"message": f"Transfer successful to {username}"})
        return Response({"error": "Insufficient funds"}, status=400)
    except User.DoesNotExist:
        return Response({"error": "Receiver not found"}, status=404)


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def save_money(request):
    amount = Decimal(request.data.get("amount", 0))
    wallet = request.user.wallet
    if amount > 0 and wallet.balance >= amount:
        wallet.balance -= amount
        wallet.savings_balance += amount
        wallet.save()
        return Response({"message": "Money saved successfully"})
    return Response({"error": "Insufficient balance"}, status=400)