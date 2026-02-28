

# Register your models here.
from django.contrib import admin
from .models import Block, Room, Student, Complaint

# Simple registration
admin.site.register(Student)
admin.site.register(Complaint)

# Customized admin view for Blocks
@admin.register(Block)
class BlockAdmin(admin.ModelAdmin):
    list_display = ('name', 'warden_name', 'capacity')

# Customized admin view for Rooms
@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('room_number', 'block', 'room_type', 'ac_type')
    list_filter = ('block', 'room_type', 'ac_type')