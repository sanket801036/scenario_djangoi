from rest_framework import permissions

class IsSeller(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # This is the updated line to check the is_seller flag on the Profile model.
        return request.user and request.user.is_authenticated and request.user.profile.is_seller