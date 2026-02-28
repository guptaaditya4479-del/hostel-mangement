from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Create a router and register our viewsets with it.
router = DefaultRouter()
router.register(r'users', views.UserViewSet)
router.register(r'blocks', views.BlockViewSet)
router.register(r'rooms', views.RoomViewSet)
router.register(r'students', views.StudentViewSet)
router.register(r'complaints', views.ComplaintViewSet)

# The API URLs are now determined automatically by the router.
urlpatterns = [
    path('', include(router.urls)),
]