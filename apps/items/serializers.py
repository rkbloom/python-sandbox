from rest_framework import serializers
from .models import Item


class ItemSerializer(serializers.ModelSerializer):
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)
    profit_margin = serializers.FloatField(read_only=True)

    class Meta:
        model = Item
        fields = [
            'id', 'name', 'type', 'price', 'cost', 'description',
            'image', 'profit_margin', 'created_by', 'created_by_username',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_by', 'created_at', 'updated_at']