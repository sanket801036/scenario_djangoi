# blog/urls.py

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PostViewSet, CommentViewSet
from rest_framework.authtoken import views as authtoken_views


# Create a router instance
router = DefaultRouter()

# Register the viewsets with the router
router.register(r'posts', PostViewSet)
router.register(r'comments', CommentViewSet)

# Define the urlpatterns list and include the router's URLs
urlpatterns = [
    path('', include(router.urls)),

]