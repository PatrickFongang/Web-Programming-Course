from django import forms
from .models import AuctionListing

class AuctionListingForm(forms.ModelForm):
    class Meta:
        fields=['title', 'description', 'price', 'image_url', 'category']
        model=AuctionListing