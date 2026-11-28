from django.contrib import admin
from .models import Account, AuctionItem, Bid

# Register your models here.
admin.site.register(Account)
admin.site.register(Bid)
admin.site.register(AuctionItem)
