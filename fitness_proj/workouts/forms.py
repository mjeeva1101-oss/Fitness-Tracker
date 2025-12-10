# workouts/forms.py
from django import forms
from .models import Workout, Attendance

class WorkoutForm(forms.ModelForm):
    class Meta:
        model = Workout
        fields = ['name', 'description', 'duration_minutes']



class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['member_name', 'status']
