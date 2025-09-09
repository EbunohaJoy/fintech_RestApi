from rest_framework import serializers
from django.contrib.auth.models import User

from mainapp.models import Wallet




class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        
        
    def create(self, validated_data):
        # create user and hash password
        user = User.objects.create_user(**validated_data)
        
        # create user wallet
        Wallet.objects.create(user=user)
        return user
    
    
    
class WalletSerializer(serializers.ModelSerializer):
    class Meta:
        model = Wallet
        fields = ["balance", "savings_balance", "last_interest_date"]
        