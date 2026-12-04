from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from auctionApp.models import Account, AuctionItem

class Command(BaseCommand):
    def handle(self, *args, **options):

        adminUser= User.objects.create(username="admin")
        adminUser.set_password("admin")
        adminUser.is_superuser = True
        adminUser.save()

        villeUser= User.objects.create(username="ville")
        villeUser.set_password("vallaton")
        villeUser.save()

        adminAccount = Account.objects.create(owner=adminUser, balance=100)
        villeAccount = Account.objects.create(owner=villeUser, balance=100)
        adminAccount.save()
        villeUser.save()

        a1 = AuctionItem.objects.create(owner=adminAccount, auction_name='AmazingAuction";--', auction_text="You won't see this anyways", start_amount=10)
        a2 = AuctionItem.objects.create(owner=adminAccount, auction_name="AmazingAuction", auction_text="Very good auction", start_amount=10)
        a3 = AuctionItem.objects.create(owner=adminAccount, auction_name="CloseWithHacking", auction_text="Try it", start_amount=1)
        a1.save()
        a2.save()
        a3.save()
        


