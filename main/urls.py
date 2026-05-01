from . import views
from django.urls import path

urlpatterns = [
    path('student/', views.student_dashboard, name='student_dashboard'),
    path('teacher/', views.teacher_dashboard, name='teacher_dashboard'),
    path('teacher/homework/', views.teacher_homework, name='teacher_homework'),
    path('journal/<int:schedule_id>/', views.journal_view, name='journal'),
    path('attendance/<int:schedule_id>/', views.attendance_view, name='attendance'),
    path('homework/<int:schedule_id>/', views.create_homework, name='create_homework'),
]