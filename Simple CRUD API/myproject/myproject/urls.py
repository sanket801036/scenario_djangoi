from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from products.views import ProductViewSet

# Create a router and register our viewsets with it.
router = DefaultRouter()
router.register(r'products', ProductViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    # Add our API URLs.
    path('api/', include(router.urls)),
    # You'll also need to include DRF's login/logout URLs for authenticated testing
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
]