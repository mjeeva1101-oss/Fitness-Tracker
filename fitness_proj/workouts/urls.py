from django.urls import path
from . import views

app_name = 'workouts'

urlpatterns = [
    path('', views.workout_list, name='workout_list'),
    path('add/', views.workout_add, name='workout_add'),
    path('edit/<int:id>/', views.workout_edit, name='workout_edit'),
    path("delete/<int:pk>/", views.workout_delete, name="workout_delete"),

    # Attendance URLs
    path('attendance/', views.attendance_list, name='attendance_list'),
    path('attendance/add/', views.attendance_add, name='attendance_add'),
    path('attendance/edit/<int:id>/', views.attendance_edit, name='attendance_edit'),
    path('attendance/delete/<int:id>/', views.attendance_delete, name='attendance_delete'),


]
