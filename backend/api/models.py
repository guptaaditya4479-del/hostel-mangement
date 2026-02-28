

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

# Model for Hostel Blocks
class Block(models.Model):
    name = models.CharField(max_length=100)
    warden_name = models.CharField(max_length=100, blank=True)
    capacity = models.PositiveIntegerField(default=0)
    
    def __str__(self):
        return self.name

# Model for Individual Rooms
class Room(models.Model):
    ROOM_TYPES = (
        ('Single', 'Single Occupancy'),
        ('Double', 'Double Occupancy'),
        ('Triple', 'Triple Occupancy'),
    )
    AC_TYPES = (
        ('AC', 'AC'),
        ('Non-AC', 'Non-AC'),
    )
    
    room_number = models.CharField(max_length=10)
    block = models.ForeignKey(Block, on_delete=models.CASCADE, related_name='rooms')
    room_type = models.CharField(max_length=10, choices=ROOM_TYPES, default='Double')
    ac_type = models.CharField(max_length=10, choices=AC_TYPES, default='Non-AC')
    
    # We can calculate occupied status from Students
    
    def __str__(self):
        return f"{self.block.name} - {self.room_number}"

# Model for Students
class Student(models.Model):
    # Link to Django's built-in User model for login
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    student_id_number = models.CharField(max_length=20, unique=True)
    contact = models.CharField(max_length=15, blank=True)
    
    # Link to a Room
    room = models.ForeignKey(Room, on_delete=models.SET_NULL, null=True, blank=True, related_name='students')
    
    def __str__(self):
        return self.user.username

# Model for Complaints
class Complaint(models.Model):
    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('In Progress', 'In Progress'),
        ('Resolved', 'Resolved'),
    )
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='complaints')
    category = models.CharField(max_length=50)
    details = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    date_filed = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.student.user.username} - {self.category} ({self.status})"