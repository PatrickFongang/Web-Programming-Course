from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    bio = models.TextField(blank=True, null=True)

class AuctionListing(models.Model):
    CATEGORY_CHOICES = [
        ('electronics', 'Electronics'),
        ('fashion', 'Fashion'),
        ('home', 'Home & Garden'),
        ('toys', 'Toys & Games'),
        ('sports', 'Sports & Outdoors'),
        ('motors', 'Motors'),
        ('collectibles', 'Collectibles & Art'),
        ('music', 'Music'),
        ('books', 'Books'),
        ('other', 'Other'),
    ]
    title=models.CharField(max_length=64)
    description=models.TextField(max_length=1000)
    price=models.DecimalField(max_digits=20, decimal_places=2)
    image_url=models.URLField(blank=True, null=True)
    category=models.CharField(max_length=64, choices=CATEGORY_CHOICES, default='other')
    created_at=models.DateTimeField(auto_now_add=True)
    active=models.BooleanField(default=True)
    owner=models.ForeignKey(User, on_delete=models.CASCADE, related_name="listings")
    winner=models.ForeignKey(User, on_delete=models.CASCADE, related_name="won_listings", null=True, blank=True)

    def __str__(self):
        return f"{self.title} - {self.price}"

class Bid(models.Model):
    listing=models.ForeignKey(AuctionListing, on_delete=models.CASCADE, related_name="bids")
    owner=models.ForeignKey(User, on_delete=models.CASCADE, related_name="bids")
    amount=models.DecimalField(max_digits=20,decimal_places=2)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.amount} by {self.owner.username} on {self.listing.title}"

class Comment(models.Model):
    listing=models.ForeignKey(AuctionListing, on_delete=models.CASCADE, related_name="comments")
    owner=models.ForeignKey(User, on_delete=models.CASCADE, related_name="comments")
    content=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"Comment by {self.owner.username} on {self.listing.title}"

class Watchlist(models.Model):
    user=models.ForeignKey(User, on_delete=models.CASCADE, related_name="watchlist")
    listing=models.ForeignKey(AuctionListing, on_delete=models.CASCADE, related_name="watchlisted_by")
    added_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.user.username} watches {self.listing.title}"