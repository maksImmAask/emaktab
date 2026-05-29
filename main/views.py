from rest_framework.decorators import api_view
from rest_framework.response import Response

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

@api_view(['GET'])
def main_view(request):
    return Response({"message": "API is working"})


@api_view(['GET'])
def students_list(request):
    students = Student.objects.all()
    serializer = StudentSerializer(students, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def teachers_list(request):
    teachers = Teacher.objects.all()
    serializer = TeacherSerializer(teachers, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def classes_list(request):
    classes = SchoolClass.objects.all()
    serializer = SchoolClassSerializer(classes, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def subjects_list(request):
    subjects = Subject.objects.all()
    serializer = SubjectSerializer(subjects, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def schedule_list(request):
    schedule = Schedule.objects.all()
    serializer = ScheduleSerializer(schedule, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def homework_list(request):
    homework = Homework.objects.all().order_by('-created_at')
    serializer = HomeworkSerializer(homework, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def grades_list(request):
    grades = Grade.objects.all()
    serializer = GradeSerializer(grades, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def attendance_list(request):
    attendance = Attendance.objects.all()
    serializer = AttendanceSerializer(attendance, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def student_dashboard_api(request, student_id):

    student = Student.objects.get(id=student_id)

    schedule = Schedule.objects.filter(
        school_class=student.school_class
    )

    return Response({
        "student": StudentSerializer(student).data,
        "schedule": ScheduleSerializer(schedule, many=True).data
    })