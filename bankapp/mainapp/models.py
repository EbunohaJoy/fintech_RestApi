from datetime import date, timezone
from django.db import models
from django.contrib.auth.models import User
from django.utils.timezone import now
from decimal import Decimal

# Create your models here.


class Wallet(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="wallet")
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    savings_balance =models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    last_interest_date = models.DateTimeField(default=now)
    
    
    def apply_daily_interest(self):
        # user gets 1% daily
        
        from django.utils import timezone
        # if self.last_interest_date < date.today():
        #    interest = self.savings_balance * Decimal("0.01")
        #    self.savings_balance += interest
        #    self.last_interest_date = date.today()
        #    self.save()
        if self.last_interest_date.date() < timezone.now().date():  # compare dates only
            interest = self.savings_balance * Decimal("0.01")
            self.savings_balance += interest
            self.last_interest_date = timezone.now()  # store full datetime
            self.save()
