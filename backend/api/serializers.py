from rest_framework import serializers
from .models import Block, Room, Student, Complaint
from django.contrib.auth.models import User

# Serializer for User (for registration)
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user

# Serializer for Student (links to User)
class StudentSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    
    class Meta:
        model = Student
        fields = ['id', 'user', 'username', 'student_id_number', 'contact', 'room']

# Serializer for Rooms
class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = '__all__'

# Serializer for Blocks
class BlockSerializer(serializers.ModelSerializer):
    rooms = RoomSerializer(many=True, read_only=True) # Nest rooms in block
    
    class Meta:
        model = Block
        fields = ['id', 'name', 'warden_name', 'capacity', 'rooms']

# Serializer for Complaints
class ComplaintSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.user.username', read_only=True)
    room_number = serializers.CharField(source='student.room.room_number', read_only=True)
    
    class Meta:
        model = Complaint
        fields = ['id', 'student', 'student_name', 'room_number', 'category', 'details', 'status', 'date_filed']