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


class StudentViewSet(ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    search_fields = ['user']
    ordering_fields = ['user']
    filterset_fields = ['school_class']


class TeacherViewSet(ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer

    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    search_fields = ['user']
    ordering_fields = ['user']
    filterset_fields = ['user']


class SchoolClassViewSet(ModelViewSet):
    queryset = SchoolClass.objects.all()
    serializer_class = SchoolClassSerializer

    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    search_fields = ['name']
    ordering_fields = ['name']
    filterset_fields = ['name']


class SubjectViewSet(ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer

    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    search_fields = ['name']
    ordering_fields = ['name']
    filterset_fields = ['name']


class ScheduleViewSet(ModelViewSet):
    queryset = Schedule.objects.all()
    serializer_class = ScheduleSerializer

    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    filterset_fields = ['lesson_number']


class HomeworkViewSet(ModelViewSet):
    queryset = Homework.objects.all().order_by('-created_at')
    serializer_class = HomeworkSerializer

    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    search_fields = ['description']
    ordering_fields = ['created_at']
    filterset_fields = ['created_at']


class GradeViewSet(ModelViewSet):
    queryset = Grade.objects.all()
    serializer_class = GradeSerializer

    filter_backends = [OrderingFilter, DjangoFilterBackend]
    ordering_fields = ['value']
    filterset_fields = ['student', 'subject', 'value']


class AttendanceViewSet(ModelViewSet):
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer

    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['student', 'date', 'status']