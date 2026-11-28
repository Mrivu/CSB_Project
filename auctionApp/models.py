import uuid
from django.db import models

from django.contrib.auth.models import User

# Create your models here.

class Account(models.Model):
    owner = models.OneToOneField(User, on_delete=models.CASCADE)
    balance = models.IntegerField(default=0)

class AuctionItem(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    owner = models.ForeignKey(Account, on_delete=models.CASCADE)
    auction_name = models.CharField(max_length=200)
    auction_text = models.CharField(max_length=200)
    start_amount = models.IntegerField(default=0)

class Bid(models.Model):
    owner = models.ForeignKey(Account, on_delete=models.CASCADE)
    auctionItem = models.ForeignKey(AuctionItem, on_delete=models.CASCADE)
    amount = models.IntegerField(default=0)