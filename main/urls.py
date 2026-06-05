from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    StudentViewSet,
    TeacherViewSet,
    SchoolClassViewSet,
    SubjectViewSet,
    ScheduleViewSet,
    HomeworkViewSet,
    GradeViewSet,
    AttendanceViewSet
)

router = DefaultRouter()

router.register('students', StudentViewSet, basename='student')
router.register('teachers', TeacherViewSet, basename='teacher')
router.register('classes', SchoolClassViewSet, basename='schoolclass')
router.register('subjects', SubjectViewSet, basename='subject')
router.register('schedule', ScheduleViewSet, basename='schedule')
router.register('homework', HomeworkViewSet, basename='homework')
router.register('grades', GradeViewSet, basename='grade')
router.register('attendance', AttendanceViewSet, basename='attendance')

urlpatterns = [
    path('api/', include(router.urls)),
]