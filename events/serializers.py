from rest_framework import serializers
from .models import Category, Event

class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category
        fields = "__all__"

class EventSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(
        source="category.name",
        read_only=True
    )

    organizer_email = serializers.EmailField(
        source="organizer.email",
        read_only=True
    )

    class Meta:
        model = Event
        fields = "__all__"
        read_only_fields = ("created_at",)

    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError(
                "Price cannot be negative."
            )
        return value

    def validate_max_capacity(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Maximum capacity must be greater than zero."
            )
        return value