from django.contrib import admin
from .models import Member

@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ('full_name','email','age','gender','height_cm','weight_kg','activity_level','diet_preference','created_at')

