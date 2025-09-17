from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken import views as authtoken_views 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/token/', authtoken_views.obtain_auth_token), 
    path('api/', include('blog.urls')),
]


