from rest_framework import viewsets, permissions
from .models import Block, Room, Student, Complaint
from .serializers import BlockSerializer, RoomSerializer, StudentSerializer, ComplaintSerializer, UserSerializer
from django.contrib.auth.models import User

# ViewSet for User (for registration)
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny] # Allow anyone to register

# ViewSet for Blocks
class BlockViewSet(viewsets.ModelViewSet):
    queryset = Block.objects.all()
    serializer_class = BlockSerializer
    # --- CHANGE THIS ---
    permission_classes = [permissions.AllowAny] # Was [permissions.IsAuthenticatedOrReadOnly]

# ViewSet for Rooms
class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer
    # --- CHANGE THIS ---
    permission_classes = [permissions.AllowAny] # Was [permissions.IsAuthenticatedOrReadOnly]

# ViewSet for Students
class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    # --- CHANGE THIS ---
    permission_classes = [permissions.AllowAny] # Was [permissions.IsAuthenticated]

# ViewSet for Complaints
class ComplaintViewSet(viewsets.ModelViewSet):
    queryset = Complaint.objects.all()
    serializer_class = ComplaintSerializer
    # --- CHANGE THIS ---
    permission_classes = [permissions.AllowAny] # Was [permissions.IsAuthenticated]
    
    # We will remove the custom get_queryset for now, since there is no 'user'
    # to filter by. We'll add this back when we build a login system.
    
    # def get_queryset(self):
    #     user = self.request.user
    #     if user.is_staff:
    #         return Complaint.objects.all() # Admin sees all
        
    #     # Regular student only sees their own
    #     try:
    #         return Complaint.objects.filter(student=user.student)
    #     except Student.DoesNotExist:
    #         return Complaint.objects.none()