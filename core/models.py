from django.core.exceptions import ValidationError
from django.db import models

# Create your models here.
class RoomType(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name
class Room(models.Model):
    name = models.CharField(max_length=100)
    room_type = models.ForeignKey(RoomType, on_delete=models.SET_NULL, null=True, related_name='rooms')

    capacity = models.PositiveIntegerField()
    price_per_hour = models.DecimalField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Message(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("confirmed", "Confirmed"),
        ("cancelled", "Cancelled"),
    ]
    room = models.ForeignKey(Room, on_delete=models.SET_NULL, null=True, related_name='messages')
    user_name = models.CharField(max_length=100)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    status = models.BooleanField(max = 50, choices=STATUS_CHOICES, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.start_time} - {self.end_time}"

    def clean(self) -> None:
        if self.start_time >= self.end_time:
            raise ValidationError("Start time must be before end time.")