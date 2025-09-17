from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import Profile, Listing

# Define an inline admin for the Profile model
class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False
    verbose_name_plural = 'profile'

# Extend the default UserAdmin to include the Profile inline
class UserAdmin(BaseUserAdmin):
    inlines = (ProfileInline,)

# Unregister the default User admin and register your custom one
admin.site.unregister(User)
admin.site.register(User, UserAdmin)

# Register the Listing model to be visible in the admin panel
admin.site.register(Listing)