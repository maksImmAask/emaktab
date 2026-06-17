from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from .models import (
    Student,
    Teacher,
    Schedule,
    Homework,
    Grade,
    Attendance,
    SchoolClass,
    Subject
)

from .serializers import (
    StudentSerializer,
    TeacherSerializer,
    ScheduleSerializer,
    HomeworkSerializer,
    GradeSerializer,
    AttendanceSerializer,
    SchoolClassSerializer,
    SubjectSerializer
)


# =========================
# STUDENT
# =========================
class StudentViewSet(ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]

    search_fields = [
        'user__username',
        'user__email'
    ]

    ordering_fields = [
        'user__username'
    ]

    filterset_fields = [
        'school_class',
        'user'
    ]


# =========================
# TEACHER
# =========================
class TeacherViewSet(ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer

    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]

    search_fields = [
        'user__username',
        'user__email'
    ]

    ordering_fields = [
        'user__username'
    ]

    filterset_fields = [
        'user'
    ]


# =========================
# SCHOOL CLASS
# =========================
class SchoolClassViewSet(ModelViewSet):
    queryset = SchoolClass.objects.all()
    serializer_class = SchoolClassSerializer

    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]

    search_fields = ['name']
    ordering_fields = ['name']
    filterset_fields = ['name']


# =========================
# SUBJECT
# =========================
class SubjectViewSet(ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer

    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]

    search_fields = ['name']
    ordering_fields = ['name']
    filterset_fields = ['name']


# =========================
# SCHEDULE
# =========================
class ScheduleViewSet(ModelViewSet):
    queryset = Schedule.objects.all()
    serializer_class = ScheduleSerializer

    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]

    search_fields = [
        'subject__name',
        'teacher__user__username'
    ]

    ordering_fields = [
        'lesson_number',
        'weekday'
    ]

    filterset_fields = [
        'lesson_number',
        'weekday',
        'school_class',
        'subject',
        'teacher'
    ]


# =========================
# HOMEWORK
# =========================
class HomeworkViewSet(ModelViewSet):
    queryset = Homework.objects.all().order_by('-created_at')
    serializer_class = HomeworkSerializer

    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]

    search_fields = ['description']

    ordering_fields = ['created_at']

    filterset_fields = ['created_at', 'schedule']


# =========================
# GRADE
# =========================
class GradeViewSet(ModelViewSet):
    queryset = Grade.objects.all()
    serializer_class = GradeSerializer

    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]

    search_fields = [
        'student__user__username',
        'subject__name'
    ]

    ordering_fields = ['value', 'date']

    filterset_fields = [
        'student',
        'subject',
        'value'
    ]


# =========================
# ATTENDANCE
# =========================
class AttendanceViewSet(ModelViewSet):
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer

    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]

    search_fields = [
        'student__user__username'
    ]

    ordering_fields = ['date']

    filterset_fields = [
        'student',
        'date',
        'status',
        'schedule'
    ]