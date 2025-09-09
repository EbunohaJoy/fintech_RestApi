from django.urls import path
from . import views
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path("register/", views.register_user),
    path("wallet/", views.wallet_balance, name="wallet_balance"),
    path("deposit/", views.deposit, name="deposit"),
    path("withdraw/", views.withdraw),
    path("transfer/", views.transfer),
    path("save/", views.save_money),

]
