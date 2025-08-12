from rest_framework import serializers
from .models import Building, Room, Schedule

class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ['id', 'name', 'building', 'capacity', 'x', 'y']

class ScheduleSerializer(serializers.ModelSerializer):
    room = RoomSerializer(read_only=True)
    class Meta:
        model = Schedule
        fields = ['id', 'room', 'start_time', 'end_time', 'event_name']

class BuildingSerializer(serializers.ModelSerializer):
    rooms = RoomSerializer(many=True, read_only=True)
    class Meta:
        model = Building
        fields = ['id', 'name', 'floors', 'rooms']