from django.shortcuts import render, redirect, get_object_or_404
from .models import Workout
from .forms import WorkoutForm
from .models import Workout, Attendance
from .forms import AttendanceForm



# List all workouts
def workout_list(request):
    workouts = Workout.objects.all()
    return render(request, 'workouts/workout_list.html', {'workouts': workouts})

# Add a new workout
def workout_add(request):
    if request.method == 'POST':
        form = WorkoutForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('workouts:workout_list')  # use namespace!
    else:
        form = WorkoutForm()
    return render(request, 'workouts/workout_form.html', {'form': form, 'title': 'Add Workout'})

# Edit an existing workout
def workout_edit(request, id):
    workout = get_object_or_404(Workout, id=id)
    if request.method == 'POST':
        form = WorkoutForm(request.POST, instance=workout)
        if form.is_valid():
            form.save()
            return redirect('workouts:workout_list')  # use namespace!
    else:
        form = WorkoutForm(instance=workout)
    return render(request, 'workouts/workout_form.html', {'form': form, 'title': 'Edit Workout'})

def workout_delete(request, pk):
    workout = get_object_or_404(Workout, pk=pk)

    if request.method == "POST":
        workout.delete()
        return redirect('workouts:workout_list')

    return render(request, "workouts/workout_confirm_delete.html", {"workout": workout})
# List attendance
def attendance_list(request):
    attendances = Attendance.objects.all()
    return render(request, 'workouts/attendance_list.html', {'attendances': attendances})

# Add attendance
def attendance_add(request):
    if request.method == 'POST':
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('workouts:attendance_list')
    else:
        form = AttendanceForm()
    return render(request, 'workouts/attendance_form.html', {'form': form, 'title': 'Add Attendance'})

# Edit attendance
def attendance_edit(request, id):
    attendance = get_object_or_404(Attendance, id=id)
    if request.method == 'POST':
        form = AttendanceForm(request.POST, instance=attendance)
        if form.is_valid():
            form.save()
            return redirect('workouts:attendance_list')
    else:
        form = AttendanceForm(instance=attendance)
    return render(request, 'workouts/attendance_form.html', {'form': form, 'title': 'Edit Attendance'})

def attendance_delete(request, id):
    attendance = get_object_or_404(Attendance, id=id)
    if request.method == 'POST':
        attendance.delete()
        return redirect('workouts:attendance_list')  # <-- add namespace here
    return render(request, 'workouts/attendance_confirm_delete.html', {'attendance': attendance})

