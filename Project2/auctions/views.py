from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse

from .models import User, AuctionListing, Bid, Watchlist
from .forms import AuctionListingForm


def index(request):
    active_listings = AuctionListing.objects.filter(active=True)
    return render(request, "auctions/index.html",{
        "listings": active_listings,
    })


def login_view(request):
    if request.method == "POST":

        # Attempt to sign user in
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        # Check if authentication successful
        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "auctions/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "auctions/login.html")


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]

        # Ensure password matches confirmation
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "auctions/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "auctions/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "auctions/register.html")

def create_listing(request):
    if request.method=="POST":
        form = AuctionListingForm(request.POST)
        if form.is_valid():
            listing=form.save(commit=False)
            listing.owner=request.user
            listing.title=listing.title.title()
            listing.save()
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "auctions/create.html", {
                "form": form
            })
    return render(request, "auctions/create.html", {
        "form": AuctionListingForm()
    })

def listing(request, listing_id):
    try:
        listing = AuctionListing.objects.get(pk=listing_id)
    except AuctionListing.DoesNotExist:
        return render(request, "auctions/listing.html", {
            "message": "Listing does not exist."
        }) 
    return render(request, "auctions/listing.html", {
        "listing": listing,
        "min_bid": listing.price + 1,
        "in_watchlist": request.user.watchlist.filter(listing=listing).exists() if request.user.is_authenticated else False,
        "category_name": dict(AuctionListing.CATEGORY_CHOICES).get(listing.category, "Unknown")
    })

def place_bid(request, listing_id):
    if request.method == "POST":
        try:
            listing = AuctionListing.objects.get(pk=listing_id)
        except AuctionListing.DoesNotExist:
            return render(request, "auctions/listing.html", {
                "message": "Listing does not exist."
            })
        
        bid_amount = float(request.POST["bid_amount"])
        if bid_amount > listing.price:
            listing.price = bid_amount
            listing.save()
            Bid.objects.create(owner=request.user, listing=listing, amount=bid_amount)
            message = "Bid placed successfully!"
            return render(request, "auctions/listing.html", {
                "listing": listing,
                "message": message,
                "in_watchlist": request.user.watchlist.filter(listing=listing).exists()
            })
        else:
            return render(request, "auctions/listing.html", {
                "listing": listing,
                "message": "Bid must be higher than current price.",
                "in_watchlist": request.user.watchlist.filter(listing=listing).exists()
            })
    return HttpResponseRedirect(reverse("listing", args=(listing_id,)))

def user_profile(request, username):
    try:
        user = User.objects.get(username=username)
    except User.DoesNotExist:
        return render(request, "auctions/user_profile.html", {
            "message": "User does not exist."
        })
    listings = AuctionListing.objects.filter(owner=user, active=True).order_by('-id')
    return render(request, "auctions/user_profile.html", {
        "listings": listings,
        "viewed_user": user
    })

def own_profile(request):
    return render(request, "auctions/own_profile.html", {
        "user": request.user,
        "listings": AuctionListing.objects.filter(owner=request.user).order_by('-active', '-id'),
        "bids": Bid.objects.filter(owner=request.user).order_by('-amount', '-id'),
        "won_listings": AuctionListing.objects.filter(winner=request.user).order_by('-id')
    })

def edit_bio(request):
    if request.method == "POST":
        bio = request.POST["bio"]
        user = request.user
        user.bio = bio
        user.save()
        return HttpResponseRedirect(reverse("own_profile"))
    return render(request, "auctions/edit_bio.html", {
        "user": request.user
    })

def close_listing(request, listing_id):
    listing = AuctionListing.objects.get(pk=listing_id)
    listing.active = False
    listing.winner = listing.bids.order_by('-amount').first().owner if listing.bids.exists() else None
    Watchlist.objects.filter(listing=listing).delete()
    listing.save()
    return render(request, "auctions/listing.html", {
        "listing": listing,
    })

def categories(request):
    categories = AuctionListing.CATEGORY_CHOICES
    return render(request, "auctions/categories.html", {
        "categories": categories
    })

def category_listings(request, category):
    listings = AuctionListing.objects.filter(category=category, active=True)
    return render(request, "auctions/category_listings.html", {
        "listings": listings,
        "category": category,
    })

def watchlist(request):
    return render(request, "auctions/watchlist.html", {
        "watchlist": request.user.watchlist.all()
    })

def toggle_watchlist(request, listing_id):
    listing = AuctionListing.objects.get(pk=listing_id)
    watchlist_entry = request.user.watchlist.filter(listing=listing).first()
    if watchlist_entry:
        watchlist_entry.delete()
    else:
        request.user.watchlist.create(listing=listing)
    return render(request, "auctions/listing.html", {
        "listing": listing,
        "in_watchlist": request.user.watchlist.filter(listing=listing).exists()
    })

def add_comment(request, listing_id):
    if request.method == "POST":
        listing = AuctionListing.objects.get(pk=listing_id)
        content = request.POST["content"]
        listing.comments.create(owner=request.user, content=content)
        return HttpResponseRedirect(reverse("listing", args=(listing_id,)))
    return HttpResponseRedirect(reverse("listing", args=(listing_id,)))

def search_results(request):
    query = request.GET.get("q", "")
    listings = AuctionListing.objects.filter(title__icontains=query, active=True)
    return render(request, "auctions/search_results.html", {
        "listings": listings,
        "query": query
    })
