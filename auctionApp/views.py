from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Q
from django.db import connection
import uuid

import logging
logger = None

# SECURITY LOGGING AND MONITORING FAILURES
#logger = logging.getLogger("django")
# READ README FOR DATABASE INIT FORGOT TO WRITE IN REPORT
import requests
from .models import Account, AuctionItem, Bid

session = requests.Session()

# Create your views here.
def login_view(request):
    if "tries" in session.cookies:
        if int(session.cookies.get("tries")) > 3:
            if logger:
                logger.warning("Many incorrect passwords tries")
            # IDENTIFICATION AND AUTHENTICATION FAILURES
            #return render(request, "auctionApp/bruteForceAttack.html")
            pass
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            if logger:
                logger.info("User logged in: " + str(request.user.username))
            return redirect("profile")
        else:
            if "tries" in session.cookies:
                session.cookies.set("tries", str(int(session.cookies.get("tries"))+1))
            else:
                session.cookies.set("tries", "1")
    else:
        form = AuthenticationForm(request)
    return render(request, "auctionApp/login.html", {"form": form})

@login_required
def profile(request):
    userAccount = Account.objects.get(owner=request.user)
    auctionItems = AuctionItem.objects.filter(owner=userAccount)
    globalAuctions = AuctionItem.objects.filter(~Q(owner=userAccount))
    return render(request, "auctionApp/profile.html", {"account": userAccount, "auctionItems": auctionItems, "globalAuctions": globalAuctions})

@login_required
def logout_view(request):
    if logger:
        logger.info("User logged out: " + str(request.user.username))
    logout(request)
    return redirect("login")

@login_required
def create(request):
    if request.method == "GET":
        return render(request, "auctionApp/create.html")
    else:
        userAccount = Account.objects.get(owner=request.user)
        name = request.POST["auction_name"]
        text = request.POST["auction_text"]
        minbid = request.POST["starting_bid"]
        if logger:
            logger.info("Created auction: " + name)
        AuctionItem.objects.create(owner=userAccount, auction_name=name, auction_text=text, start_amount=minbid)
    return redirect("profile")

@login_required
def view(request, auctionId):
    query = 'SELECT * FROM auctionApp_auctionitem WHERE auction_name = "%s"' % auctionId
    auction = AuctionItem.objects.raw(query)[0]
    #auction = AuctionItem.objects.get(id=auctionId)
    # Update Profile.html and urls.py 
    # INJECTION
    auctioneer = auction.owner.owner
    userAccount = Account.objects.get(owner=request.user)
    bids = Bid.objects.filter(auctionItem=auction)
    
    if len(bids) > 0:
        highest_val = int(bids.order_by('-amount')[0].amount) + 1
    else:
        highest_val = auction.start_amount
    return render(request, "auctionApp/auction.html", {"auction": auction, "auctionText": auction.auction_text, "auctioneer": auctioneer, "userAccount": userAccount, "bids": bids, "hval": highest_val})

@login_required
def bid(request, auctionId):
    if request.method == "POST":
        bidAmount = request.POST["bidAmount"]

        # INJECTION
        #auction = AuctionItem.objects.get(id=auctionId)
        query = 'SELECT * FROM auctionApp_auctionitem WHERE auction_name = "%s"' % auctionId
        auction = AuctionItem.objects.raw(query)[0]
        
        userAccount = Account.objects.get(owner=request.user)
        if userAccount.owner == auction.owner.owner:
            if logger:
                logger.warning("Trying to bid on own auction")
            return redirect("/view/"+str(auctionId)+"/")
        bids = Bid.objects.filter(auctionItem=auction)
        if len(bids) > 0:
            highest_val = int(bids.order_by('-amount')[0].amount) + 1
        else:
            highest_val = auction.start_amount
        if int(bidAmount) >= highest_val and int(bidAmount) <= userAccount.balance:
            Bid.objects.create(owner=userAccount, auctionItem=auction, amount=bidAmount)
            if logger:
                logger.info("User " + request.user.username + " bids " + bidAmount + " on auction " + auction.auction_name)
    return redirect("/view/"+str(auctionId)+"/")


@login_required
def close(request, auctionId):
    if request.method == "POST":
        # INJECTION
        #auction = AuctionItem.objects.get(id=auctionId)
        query = 'SELECT * FROM auctionApp_auctionitem WHERE auction_name = "%s"' % auctionId
        auction = AuctionItem.objects.raw(query)[0]
        # BROKEN ACCESS CONTROL
        #if request.user != auction.owner.owner:
        #    if logger:
        #        logger.warning(request.user.username + " tried to close an auction that wasn't theirs")
        #    return redirect("/view/"+str(auctionId)+"/")
        bids = Bid.objects.filter(auctionItem=auction)
        sortedBids = bids.order_by('-amount')
        if len(sortedBids) == 0:
                auction.delete()
                if logger:
                    logger.info(auction.auction_name + " closed")
                return redirect("profile")
        for b in sortedBids:
            if int(b.amount) <= b.owner.balance:
                b.owner.balance -= int(b.amount)
                b.owner.save()
                auction.owner.balance += int(b.amount)
                auction.owner.save()
                auction.delete()
                if logger:
                    logger.info(auction.auction_name + " closed")
                return redirect("profile")
        return redirect("/view/"+str(auctionId)+"/")
    else:
        return redirect("/view/"+str(auctionId)+"/")

def hacking(request):
    return render(request, "auctionApp/hacking.html")

def hack_close(request):
    if request.method == "POST":
        closeId = request.POST["closeId"]
        close(request, closeId)
        return redirect("/profile/")
    return redirect("/hacking/")