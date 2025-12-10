from django.db import models

class Workout(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    duration_minutes = models.IntegerField()
    

    def __str__(self):
        return self.name

class Attendance(models.Model):
    member_name = models.CharField(max_length=100)  # or ForeignKey if you have a Member model
    status = models.CharField(max_length=20)        # e.g., "Present" or "Absent"

    def __str__(self):
        return f"{self.member_name} - {self.status}"



