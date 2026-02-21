from urllib import request
from django.shortcuts import render
from django.shortcuts import render, redirect

# Create your views here.
#from django.shortcuts import render
from .models import *

def home(request):
  return render(request, 'home.html')

def welcome(request):
    return render(request, 'welcome.html')

def students(request):
  return render(request, 'students.html', {'data': Student.objects.all()})

def teachers(request):
  return render(request, 'teachers.html', {'data': Teacher.objects.all()})

def admissions(request):
  return render(request, 'admissions.html', {'data': Admission.objects.all()})

def tests(request):
    return render(request, 'tests.html', {'data': Test.objects.all()})

def fees(request):
  return render(request, 'fees.html', {'data': Fees.objects.all()})

def activities(request):
    return render(request, 'activities.html', {'data': Activity.objects.all()})

def teacher_dashboard(request):
  return render(request,'teacher_dashboard.html')

def student_dashboard(request):
  return render(request,'student_dashboard.html')

def student_track(request):
    return render(request, 'student_location.html')

def registerform(request):
    return render(request, 'register.html')

def user_logout(request):
   return render(request, 'login.html')

#from django.db.models import Sum

#def dashboard(request):
    #total_students = Student.objects.count()
    #total_teachers = Teacher.objects.count()
    #total_activities = Activity.objects.count()
    #total_fees = Fees.objects.aggregate(Sum('total_fees'))['total_fees__sum'] or 0

    #context = {
     #  'teachers': total_teachers,
    #       'fees': total_fees
#    }

 #   return render(request, 'dashboard.html', context)

from django.db.models import Sum

def dashboard(request):
    students = Student.objects.count()
    teachers = Teacher.objects.count()
    admissions = Admission.objects.count()
    tests = Test.objects.count()
    activities = Activity.objects.count()
    fees = Fees.objects.aggregate(Sum('total_fees'))['total_fees__sum'] or 0
    maps = Map.objects.all()  # Assuming you have a Map model for the campus map
    logout=logout.objects.all()  # Assuming you have a Logout model to track logouts
    context = {
        'students': students,
        'teachers': teachers,
        'admissions': admissions,
        'tests': tests,
        'activities': activities,
        'fees': fees,
        'maps': maps,
        'logout':login,
        
   }
    return render(request, 'dashboard.html', context)
    


from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect
from django.contrib.auth import authenticate, login, logout

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            role = user.profile.role

            if role == 'Admin':
               return redirect('/')
            elif role == 'Teacher':
                return redirect('/teacher_dashboard/')
            else:
                return redirect('/student_dashboard/')
        else:
            return render(request, 'dashboard.html', {'error': 'Invalid credentials'})
    return render(request,'login.html')

def user_logout(request):
   logout(request)
   return redirect('/login/')




from django.contrib.auth.decorators import login_required
from django.db.models import Sum

@login_required
def dashboard(request):
    students = Student.objects.count()
    teachers = Teacher.objects.count()
    admissions = Admission.objects.count()
    tests = Test.objects.count()
    activities = Activity.objects.count()
    fees = Fees.objects.aggregate(Sum('total_fees'))['total_fees__sum'] or 0
    maps = Map.objects.all()  # Assuming you have a Map model for the campus map
    logout=logout.objects.all()  # Assuming you have a Logout model to track logouts
    context = {
        'students': students,
        'teachers': teachers,
        'admissions': admissions,
        'tests': tests,
        'activities': activities,
        'fees': fees,
        'maps': maps,
        'logout': logout,
   }
    return render(request, 'dashboard.html', context)

@login_required
def teacher_dashboard(request):
    return render(request, 'teacher_dashboard.html')

@login_required
def student_dashboard(request):
    return render(request, 'student_dashboard.html')

@login_required
def dashboard(request):
    if request.method == "GET":
        # some logic here
        # but missing return statement
     return render(request, 'dashboard.html')
    

from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages

@login_required
def user_register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        password_confirm = request.POST['confirm_password']
        if password == password_confirm:
            if User.objects.filter(username=username).exists():
                messages.error(request, "Username already exists")
            else:
                User.objects.create_user(
                    username=username,
                    password=password_confirm
                )
                messages.success(request, "Registration successful! Please login.")
                return redirect('login')   # ✅ Redirect to Login page
        else:
            messages.error(request, "Passwords do not match")

    return render(request, 'register.html')

@login_required
def user_logout(request):
   logout(request)
   return redirect('/login/')
#Welcome Page
  # ↓
#Login / Register
 #  ↓
#Dashboard

@login_required
def user_student_dashboard(request):
    user_student_dashboard = Student.objects.filter(user=request.user).first()  # Assuming a one-to-one relationship between User and Student
    context = {
        'student_dashboard': user_student_dashboard,
    }
    return render(request, 'student_dashboard.html', context)
