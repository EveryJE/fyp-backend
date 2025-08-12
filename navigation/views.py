from rest_framework import viewsets
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Building, Room, Schedule
from .serializers import BuildingSerializer, RoomSerializer, ScheduleSerializer
from .nlp import parse_query

class BuildingViewSet(viewsets.ModelViewSet):
    queryset = Building.objects.all()
    serializer_class = BuildingSerializer

class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer

class ScheduleViewSet(viewsets.ModelViewSet):
    queryset = Schedule.objects.all()
    serializer_class = ScheduleSerializer

class NLPQueryView(APIView):
    def post(self, request):
        query = request.data.get('query', '')
        result = parse_query(query)
        return Response(result)