from django.urls import path
from . import views

app_name = 'members'

urlpatterns = [
    path('', views.register_view, name='register'),  # use register_view instead of register
    path('success/', views.register_success, name='register_success'),
    path('calorie/', views.calorie_calculator, name='calorie_calculator'),
    path('diet-plan/', views.diet_plan, name='diet_plan'),

]
