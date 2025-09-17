# marketapp/urls.py

from rest_framework.routers import DefaultRouter
from .views import ListingViewSet

# Create a router and register your viewsets
router = DefaultRouter()
router.register('listings', ListingViewSet, basename='listing')

# No other URLs are needed in this file. The router.urls object
# will be included in the project's urls.py file.