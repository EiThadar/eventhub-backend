from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Category, Event
from .serializers import CategorySerializer, EventSerializer

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class EventViewSet(viewsets.ModelViewSet):
    serializer_class = EventSerializer

    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter
    ]

    search_fields = [
        "title",
        "description",
        "category__name",
        "organizer__email"
    ]

    ordering_fields = [
        "price",
        "event_date",
        "registered_attendees"
    ]

    def get_queryset(self):
        queryset = Event.objects.all().select_related(
            "category", "organizer"
        ).prefetch_related("attendees")

        category = self.request.query_params.get("category")
        is_active = self.request.query_params.get("is_active")

        if category:
            queryset = queryset.filter(category__slug=category)

        if is_active is not None:
            if is_active.lower() == "true":
                queryset = queryset.filter(is_active=True)
            elif is_active.lower() == "false":
                queryset = queryset.filter(is_active=False)

        return queryset

    @action(detail=False, methods=["get"])
    def active(self, request):
        events = Event.objects.active_events()
        serializer = self.get_serializer(events, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=["get"])
    def affordable(self, request):
        events = Event.objects.affordable_or_web_dev()
        serializer = self.get_serializer(events, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=["get"])
    def over_capacity(self, request):
        events = Event.objects.over_capacity()
        serializer = self.get_serializer(events, many=True)
        return Response(serializer.data)