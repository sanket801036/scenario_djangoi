from rest_framework import viewsets, mixins
from .models import Listing
from .serializers import ListingSerializer
from .permissions import IsSeller
from rest_framework.throttling import UserRateThrottle, AnonRateThrottle

class ListingCreationThrottle(UserRateThrottle):
    scope = 'listing_creation'

class AnonListingCreationThrottle(AnonRateThrottle):
    scope = 'listing_creation'

class ListingViewSet(
    mixins.CreateModelMixin,
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    viewsets.GenericViewSet
):
    queryset = Listing.objects.all()
    serializer_class = ListingSerializer
    permission_classes = [IsSeller]
    throttle_classes = [ListingCreationThrottle, AnonListingCreationThrottle]
    
    def get_throttles(self):
        if self.action == 'create':
            return [ListingCreationThrottle(), AnonListingCreationThrottle()]
        return []

    # This is the new method to automatically assign the seller.
    def perform_create(self, serializer):
        serializer.save(seller=self.request.user)