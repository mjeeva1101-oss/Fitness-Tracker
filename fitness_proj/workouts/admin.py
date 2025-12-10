# workouts/admin.py
from django.contrib import admin
from .models import Workout, Attendance

admin.site.register(Workout)
admin.site.register(Attendance)
