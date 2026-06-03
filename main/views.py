from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework import status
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
    return Response({
        "message": "API is working"
    })
@api_view(['GET', 'POST'])
def students_list(request):

    if request.method == 'GET':
        serializer = StudentSerializer(Student.objects.all(), many=True)
        return Response(serializer.data)

    serializer = StudentSerializer(data=request.data, many=True)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def student_detail(request, pk):

    student = get_object_or_404(Student, id=pk)

    if request.method == 'GET':
        return Response(StudentSerializer(student).data)

    if request.method == 'PUT':
        serializer = StudentSerializer(student, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    if request.method == 'PATCH':
        serializer = StudentSerializer(
            student,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    student.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['GET', 'POST'])
def teachers_list(request):

    if request.method == 'GET':
        serializer = TeacherSerializer(Teacher.objects.all(), many=True)
        return Response(serializer.data)

    serializer = TeacherSerializer(data=request.data, many=True)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def teacher_detail(request, pk):

    teacher = get_object_or_404(Teacher, id=pk)

    if request.method == 'GET':
        return Response(TeacherSerializer(teacher).data)

    if request.method == 'PUT':
        serializer = TeacherSerializer(teacher, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    if request.method == 'PATCH':
        serializer = TeacherSerializer(
            teacher,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    teacher.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['GET', 'POST'])
def classes_list(request):

    if request.method == 'GET':
        serializer = SchoolClassSerializer(
            SchoolClass.objects.all(),
            many=True
        )
        return Response(serializer.data)

    serializer = SchoolClassSerializer(data=request.data, many=True)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def class_detail(request, pk):

    school_class = get_object_or_404(
        SchoolClass,
        id=pk
    )

    if request.method == 'GET':
        return Response(
            SchoolClassSerializer(school_class).data
        )

    if request.method == 'PUT':
        serializer = SchoolClassSerializer(
            school_class,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    if request.method == 'PATCH':
        serializer = SchoolClassSerializer(
            school_class,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    school_class.delete()

    return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['GET', 'POST'])
def subjects_list(request):

    if request.method == 'GET':
        serializer = SubjectSerializer(
            Subject.objects.all(),
            many=True
        )
        return Response(serializer.data)

    serializer = SubjectSerializer(data=request.data, many=True)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def subject_detail(request, pk):

    subject = get_object_or_404(
        Subject,
        id=pk
    )

    if request.method == 'GET':
        return Response(
            SubjectSerializer(subject).data
        )

    if request.method == 'PUT':
        serializer = SubjectSerializer(
            subject,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    if request.method == 'PATCH':
        serializer = SubjectSerializer(
            subject,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    subject.delete()

    return Response(status=status.HTTP_204_NO_CONTENT)
@api_view(['GET', 'POST'])
def schedule_list(request):

    if request.method == 'GET':
        serializer = ScheduleSerializer(
            Schedule.objects.all(),
            many=True
        )
        return Response(serializer.data)

    serializer = ScheduleSerializer(data=request.data, many=True)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def schedule_detail(request, pk):

    schedule = get_object_or_404(
        Schedule,
        id=pk
    )

    if request.method == 'GET':
        return Response(
            ScheduleSerializer(schedule).data
        )

    if request.method == 'PUT':
        serializer = ScheduleSerializer(
            schedule,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    if request.method == 'PATCH':
        serializer = ScheduleSerializer(
            schedule,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    schedule.delete()

    return Response(status=status.HTTP_204_NO_CONTENT)
@api_view(['GET', 'POST'])
def homework_list(request):

    if request.method == 'GET':
        serializer = HomeworkSerializer(
            Homework.objects.all().order_by('-created_at'),
            many=True
        )
        return Response(serializer.data)

    serializer = HomeworkSerializer(data=request.data, many=True)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def homework_detail(request, pk):

    homework = get_object_or_404(
        Homework,
        id=pk
    )

    if request.method == 'GET':
        return Response(
            HomeworkSerializer(homework).data
        )

    if request.method == 'PUT':
        serializer = HomeworkSerializer(
            homework,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    if request.method == 'PATCH':
        serializer = HomeworkSerializer(
            homework,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    homework.delete()

    return Response(status=status.HTTP_204_NO_CONTENT)
@api_view(['GET', 'POST'])
def grades_list(request):

    if request.method == 'GET':
        serializer = GradeSerializer(
            Grade.objects.all(),
            many=True
        )
        return Response(serializer.data)

    serializer = GradeSerializer(data=request.data, many=True)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def grade_detail(request, pk):

    grade = get_object_or_404(
        Grade,
        id=pk
    )

    if request.method == 'GET':
        return Response(
            GradeSerializer(grade).data
        )

    if request.method == 'PUT':
        serializer = GradeSerializer(
            grade,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    if request.method == 'PATCH':
        serializer = GradeSerializer(
            grade,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    grade.delete()

    return Response(status=status.HTTP_204_NO_CONTENT)
@api_view(['GET', 'POST'])
def attendance_list(request):

    if request.method == 'GET':
        serializer = AttendanceSerializer(
            Attendance.objects.all(),
            many=True
        )
        return Response(serializer.data)

    serializer = AttendanceSerializer(data=request.data, many=True)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def attendance_detail(request, pk):

    attendance = get_object_or_404(
        Attendance,
        id=pk
    )

    if request.method == 'GET':
        return Response(
            AttendanceSerializer(attendance).data
        )

    if request.method == 'PUT':
        serializer = AttendanceSerializer(
            attendance,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    if request.method == 'PATCH':
        serializer = AttendanceSerializer(
            attendance,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    attendance.delete()

    return Response(status=status.HTTP_204_NO_CONTENT)