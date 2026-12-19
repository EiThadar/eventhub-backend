from django.db import models
from django.db.models import Q, F

class EventManager(models.Manager):

    def active_events(self):
        return self.filter(
            is_active=True
        ).select_related(
            "category", "organizer"
        ).prefetch_related("attendees")

    def affordable_or_web_dev(self):
        return self.filter(
            Q(price__lt=50.00) |
            Q(category__slug="web-dev")
        )

    def over_capacity(self):
        return self.filter(
            registered_attendees__gt=F("max_capacity")
        )