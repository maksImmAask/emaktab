from django.urls import path
from . import views

urlpatterns = [
    path('admin-panel/', views.admin_dashboard, name='admin_dashboard'),

    path('class/add/', views.class_create, name='class_create'),
    path('class/edit/<int:pk>/', views.class_update, name='class_update'),
    path('class/delete/<int:pk>/', views.class_delete, name='class_delete'),

    path('subject/add/', views.subject_create, name='subject_create'),
    path('subject/edit/<int:pk>/', views.subject_update, name='subject_update'),
    path('subject/delete/<int:pk>/', views.subject_delete, name='subject_delete'),

    path('teacher/add/', views.teacher_create, name='teacher_create'),
    path('teacher/edit/<int:pk>/', views.teacher_update, name='teacher_update'),
    path('teacher/delete/<int:pk>/', views.teacher_delete, name='teacher_delete'),

    path('student/add/', views.student_create, name='student_create'),
    path('student/edit/<int:pk>/', views.student_update, name='student_update'),
    path('student/delete/<int:pk>/', views.student_delete, name='student_delete'),

    path('admin/class-subject/create/', views.class_subject_create, name='class_subject_create'),
    path('admin/class-subject/edit/<int:pk>/', views.class_subject_update, name='class_subject_update'),
    path('admin/class-subject/delete/<int:pk>/', views.class_subject_delete, name='class_subject_delete'),

    path('admin/schedule/create/', views.schedule_create, name='schedule_create'),
    path('admin/schedule/edit/<int:pk>/', views.schedule_update, name='schedule_update'),
    path('admin/schedule/delete/<int:pk>/', views.schedule_delete, name='schedule_delete'),

    path('admin/homework/create/', views.homework_create, name='homework_create'),
    path('admin/homework/edit/<int:pk>/', views.homework_update, name='homework_update'),
    path('admin/homework/delete/<int:pk>/', views.homework_delete, name='homework_delete'),

    path('admin/grade/create/', views.grade_create, name='grade_create'),
    path('admin/grade/edit/<int:pk>/', views.grade_update, name='grade_update'),
    path('admin/grade/delete/<int:pk>/', views.grade_delete, name='grade_delete'),

    path('admin/schedule/', views.admin_schedule, name='admin_schedule'),
    path('admin/class-subjects/', views.admin_class_subjects, name='admin_class_subjects'),
    path('admin/homework/', views.admin_homework, name='admin_homework'),
    path('admin/grades/', views.admin_grades, name='admin_grades'),
    path('admin/classes/', views.admin_classes, name='admin_classes'),
    path('admin/students/', views.admin_students, name='admin_students'),
    path('admin/teachers/', views.admin_teachers, name='admin_teachers'),
    path('admin/subjects/', views.admin_subjects, name='admin_subjects'),
    path('admin/attendance/today/', views.admin_attendance_today, name='admin_attendance_today'),
]