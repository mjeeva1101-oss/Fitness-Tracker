from django.db import models
from django.contrib.auth.models import User

class Member(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    age = models.PositiveIntegerField()
    gender_choices = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    gender = models.CharField(max_length=1, choices=gender_choices)
    height_cm = models.PositiveIntegerField(help_text="Height in cm")
    weight_kg = models.FloatField(help_text="Weight in kg")
    activity_level_choices = [
        ('sedentary', 'Sedentary (little or no exercise)'),
        ('light', 'Lightly active (1-3 days/week)'),
        ('moderate', 'Moderately active (3-5 days/week)'),
        ('very', 'Very active (6-7 days/week)'),
        ('extra', 'Extra active (physical job / training)'),
    ]
    activity_level = models.CharField(max_length=20, choices=activity_level_choices, default='sedentary')
    diet_preference_choices = [
        ('veg', 'Vegetarian'),
        ('nonveg', 'Non-Vegetarian'),
    ]
    diet_preference = models.CharField(max_length=10, choices=diet_preference_choices, default='veg')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name


class Attendance(models.Model):
    member_name = models.CharField(max_length=100)
    date = models.DateField(auto_now_add=True)
    status_choices = (
        ('Present', 'Present'),
        ('Absent', 'Absent'),
    )
    status = models.CharField(max_length=10, choices=status_choices, default='Present')

    def __str__(self):
        return f"{self.member_name} - {self.date} - {self.status}"




