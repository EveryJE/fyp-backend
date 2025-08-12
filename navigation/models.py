from django.db import models
import uuid

class Building(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    floors = models.IntegerField()

    def __str__(self):
        return self.name

class Room(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    building = models.ForeignKey(Building, related_name='rooms', on_delete=models.CASCADE)
    capacity = models.IntegerField()
    x = models.FloatField()
    y = models.FloatField()

    def __str__(self):
        return f"{self.name} ({self.building.name})"

class Schedule(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    room = models.ForeignKey(Room, related_name='schedules', on_delete=models.CASCADE)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    event_name = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.event_name} in {self.room.name}"