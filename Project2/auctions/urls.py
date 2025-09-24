from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("register", views.register, name="register"),
    path("create", views.create_listing, name="create_listing"),
    path("listing/<int:listing_id>", views.listing, name="listing"),
    path("place_bid/<int:listing_id>", views.place_bid, name="place_bid"),
    path("user/<str:username>", views.user_profile, name="user_profile"),
    path("own_profile", views.own_profile, name="own_profile"),
    path("edit_bio", views.edit_bio, name="edit_bio"),
    path("close_listing/<int:listing_id>", views.close_listing, name="close_listing"),
    path("categories", views.categories, name="categories"),
    path("categories/<str:category>", views.category_listings, name="category_listings"),
    path("watchlist", views.watchlist, name="watchlist"),
    path("watchlist/<int:listing_id>", views.toggle_watchlist, name="toggle_watchlist"),
    path("comment/<int:listing_id>", views.add_comment, name="add_comment"),
    path("search", views.search_results, name="search_results"),
]
