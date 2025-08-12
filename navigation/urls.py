from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BuildingViewSet, RoomViewSet, ScheduleViewSet,NLPQueryView

router = DefaultRouter()
router.register(r'buildings', BuildingViewSet)
router.register(r'rooms', RoomViewSet)
router.register(r'schedules', ScheduleViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('nlp/', NLPQueryView.as_view(), name='nlp-query'),
]