# your_project/urls.py

from django.contrib import admin
from django.urls import path, include

# 1. Import the necessary views from Simple JWT.
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

# 2. Import the router from your app's urls.py
from marketapp.urls import router

urlpatterns = [
    # Admin URL is standard
    path('admin/', admin.site.urls),
    
    # 3. Add the token authentication URLs here. These must match
    #    the paths you are using in Postman.
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # 4. Include the router's URLs for your API endpoints.
    #    Make sure this path prefix is correct ('api/').
    path('api/', include(router.urls)),
]