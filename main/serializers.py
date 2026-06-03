from rest_framework import serializers
from .models import *


class SchoolClassListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        classes = [SchoolClass(**item) for item in validated_data]
        return SchoolClass.objects.bulk_create(classes)


class SchoolClassSerializer(serializers.ModelSerializer):
    class Meta:
        model = SchoolClass
        fields = '__all__'
        list_serializer_class = SchoolClassListSerializer


class StudentListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        students = [Student(**item) for item in validated_data]
        return Student.objects.bulk_create(students)


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'
        list_serializer_class = StudentListSerializer


class TeacherListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        teachers = [Teacher(**item) for item in validated_data]
        return Teacher.objects.bulk_create(teachers)


class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'
        list_serializer_class = TeacherListSerializer


class SubjectListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        subjects = [Subject(**item) for item in validated_data]
        return Subject.objects.bulk_create(subjects)


class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = '__all__'
        list_serializer_class = SubjectListSerializer


class ScheduleListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        schedules = [Schedule(**item) for item in validated_data]
        return Schedule.objects.bulk_create(schedules)


class ScheduleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Schedule
        fields = '__all__'
        list_serializer_class = ScheduleListSerializer


class HomeworkListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        homeworks = [Homework(**item) for item in validated_data]
        return Homework.objects.bulk_create(homeworks)


class HomeworkSerializer(serializers.ModelSerializer):
    class Meta:
        model = Homework
        fields = '__all__'
        list_serializer_class = HomeworkListSerializer


class GradeListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        grades = [Grade(**item) for item in validated_data]
        return Grade.objects.bulk_create(grades)


class GradeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Grade
        fields = '__all__'
        list_serializer_class = GradeListSerializer


class AttendanceListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        attendance_records = [Attendance(**item) for item in validated_data]
        return Attendance.objects.bulk_create(attendance_records)


class AttendanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendance
        fields = '__all__'
        list_serializer_class = AttendanceListSerializer