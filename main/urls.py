from django.urls import path
from . import views

urlpatterns = [
    path('api/students/', views.students_list),
    path('api/teachers/', views.teachers_list),
    path('api/classes/', views.classes_list),
    path('api/subjects/', views.subjects_list),
    path('api/schedule/', views.schedule_list),
    path('api/homework/', views.homework_list),
    path('api/grades/', views.grades_list),
    path('api/attendance/', views.attendance_list),
    path('api/students/<int:pk>/', views.student_detail),
    path('api/teachers/<int:pk>/', views.teacher_detail),
    path('api/classes/<int:pk>/', views.class_detail),
    path('api/subjects/<int:pk>/', views.subject_detail),
    path('api/schedule/<int:pk>/', views.schedule_detail),
    path('api/homework/<int:pk>/', views.homework_detail),
    path('api/grades/<int:pk>/', views.grade_detail),
    path('api/attendance/<int:pk>/', views.attendance_detail),
]