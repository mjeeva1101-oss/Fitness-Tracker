from django.shortcuts import render, redirect
from .forms import RegistrationForm
from .models import Member
from django.urls import reverse
from django.http import JsonResponse
from django.contrib.auth.models import User
from django.contrib import messages

# form register
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages

def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken!")
            return render(request, "members/register.html")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered!")
            return render(request, "members/register.html")

        # Create the user
        User.objects.create_user(username=username, email=email, password=password)
        return redirect("members:register_success")  # Redirect to success page

    return render(request, "members/register.html")


# register form
def register_success(request):
    return render(request, "members/register_success.html")
# --- Calorie calculator page (also server-side example) ---
def calorie_calculator(request):
    # If POST (server-side calculation), compute and show
    result = None
    if request.method == 'POST':
        age = int(request.POST.get('age'))
        gender = request.POST.get('gender')
        height_cm = float(request.POST.get('height_cm'))
        weight_kg = float(request.POST.get('weight_kg'))
        activity = request.POST.get('activity_level')

        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age + (5 if gender == 'M' else -161)
        multipliers = {
            'sedentary': 1.2,
            'light': 1.375,
            'moderate': 1.55,
            'very': 1.725,
            'extra': 1.9,
        }
        tdee = bmr * multipliers.get(activity, 1.2)
        # Suggest deficit for weight loss (e.g., 500 kcal/day)
        target_loss = max(1200, tdee - 500)  # minimum floor
        result = {
            'bmr': round(bmr,1),
            'tdee': round(tdee,1),
            'target_loss_calories': round(target_loss,1),
        }
    return render(request, 'members/calorie_calculator.html', {'result': result})

# --- Diet planner: generate simple meal plan based on calories and preference ---
def diet_plan(request):
    plan = None
    if request.method == 'POST':
        calories = float(request.POST.get('calories'))  # user's target calories
        pref = request.POST.get('diet_preference', 'veg')

        # Simple macro split: 40% carbs, 30% protein, 30% fat
        carbs_kcal = calories * 0.40
        protein_kcal = calories * 0.30
        fat_kcal = calories * 0.30
        grams = {
            'carbs_g': round(carbs_kcal / 4),
            'protein_g': round(protein_kcal / 4),
            'fat_g': round(fat_kcal / 9),
        }

        # Make 3 meals + 2 snacks allocation
        meals = {
            'breakfast': round(calories * 0.25),
            'lunch': round(calories * 0.35),
            'dinner': round(calories * 0.30),
            'snack1': round(calories * 0.05),
            'snack2': round(calories * 0.05),
        }

        # Food suggestions (very simple)
        if pref == 'veg':
            suggestions = {
                'breakfast': ['Oats porridge + banana + milk or soy milk (or egg white if not strict veg)'],
                'lunch': ['Brown rice or chapati + dal + mixed vegetables + curd'],
                'dinner': ['Quinoa / millet + paneer or tofu curry + salad'],
                'snack1': ['Fruit (banana / apple)'],
                'snack2': ['Roasted chickpeas or nuts (small handful)'],
            }
        else:
            suggestions = {
                'breakfast': ['Oats + 2 boiled eggs + fruit'],
                'lunch': ['Brown rice + grilled chicken or fish + veggies'],
                'dinner': ['Grilled fish/chicken + salad + sweet potato'],
                'snack1': ['Greek yogurt or boiled egg'],
                'snack2': ['Nuts or whey protein shake (if used)'],
            }

        plan = {
            'calories': calories,
            'macros': grams,
            'meals': meals,
            'suggestions': suggestions,
        }
    return render(request, 'members/diet_plan.html', {'plan': plan})

