from django.urls import path
from . import views

urlpatterns = [
    path('', views.welcome, name='welcome'),  
    path('register/', views.registerform, name='register'), # Welcome Page
    path('login/', views.user_login, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('teacher-dashboard/', views.teacher_dashboard, name='teacher_dashboard'),
    path('student-dashboard/', views.student_dashboard, name='student_dashboard'),
    path('student_dashboard/', views.user_student_dashboard, name='student-dashboard'),
    #path('teachers/', views.user_teacher_dashboard, name='teacher_dashboard'),

    path('students/', views.students),
    path('teachers/', views.teachers),
    path('admissions/', views.admissions),
    path('tests/', views.tests),
    path('fees/', views.fees),
    path('activities/', views.activities),
    path('student-track/', views.student_track, name='student_track'),
    path('logout/', views.user_login, name='login'), #for logout, redirect to login page


]




















#from django.urls import path
#from . import views

#urlpatterns = [
  #  path('', views.welcome, name='welcome'),
  #  path('login/', views.user_login),
  #  path('', views.home),
  #  path('', views.dashboard),
  #  path('students/', views.students),
 #   path('teachers/', views.teachers),
  #  path('admissions/', views.admissions),
  #  path('tests/', views.tests),
 #   path('fees/', views.fees),
 #   path('activities/', views.activities),
  ## path('teacher-dashboard/', views.teacher_dashboard),
  #  path('student-dashboard/', views.student_dashboard),

#]

#from Vidyon import views
#path('teacher/dashboard/',views.teacher_dashboard, name='teacher_dashboard'),


