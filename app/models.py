from django.db import models

class EventType(models.TextChoices):
    CONNECT = "c"
    DISCONNECT = "d"
    RECEIVE = "r"
    ERROR = "e"

class Log(models.Model):
    event_type = models.CharField(max_length=1, choices=EventType.choices)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "logs"
