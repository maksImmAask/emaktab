from django.urls import path
from . import views

urlpatterns = [
    path('api/students/', views.students_list),
    path('api/teachers/', views.teachers_list),
    path('api/schedule/', views.schedule_list),
    path('api/homework/', views.homework_list),
    path('api/grades/', views.grades_list),
    path('api/attendance/', views.attendance_list),
]