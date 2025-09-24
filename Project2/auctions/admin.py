from django.contrib import admin

# Register your models here.
from .models import User, AuctionListing, Bid, Comment, Watchlist
from .forms import AuctionListingForm
from django import forms

admin.site.register(User)
admin.site.register(Bid)
admin.site.register(Comment)
admin.site.register(AuctionListing)
admin.site.register(Watchlist)