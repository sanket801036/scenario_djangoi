# my_app/serializers.py

from rest_framework import serializers
from .models import Listing

class ListingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Listing
        # Explicitly define the fields you want to allow for input
        fields = ['id', 'title', 'description', 'price', 'created_at', 'seller']
        # The seller field should be read-only so it's not expected in the request body
        read_only_fields = ['id', 'created_at', 'seller']