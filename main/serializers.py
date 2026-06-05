from rest_framework import serializers
from .models import *

class SchoolClassListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        classes = [SchoolClass(**item) for item in validated_data]
        return SchoolClass.objects.bulk_create(classes)
class SchoolClassSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = SchoolClass
        fields = ['url', 'id', 'name']
        list_serializer_class = SchoolClassListSerializer
        def get_serializer_context(self):
            return {'request': self.request}
class StudentListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        students = [Student(**item) for item in validated_data]
        return Student.objects.bulk_create(students)
class StudentSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Student
        fields = ['url', 'id', 'school_class', 'user']
        list_serializer_class = StudentListSerializer
        def get_serializer_context(self):
            return {'request': self.request}


class TeacherListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        teachers = [Teacher(**item) for item in validated_data]
        return Teacher.objects.bulk_create(teachers)


class TeacherSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Teacher
        fields = ['url', 'id', 'user']
        list_serializer_class = TeacherListSerializer
        def get_serializer_context(self):
            return {'request': self.request}


class SubjectListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        subjects = [Subject(**item) for item in validated_data]
        return Subject.objects.bulk_create(subjects)


class SubjectSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Subject
        fields = ['url', 'id', 'name']
        list_serializer_class = SubjectListSerializer
        def get_serializer_context(self):
            return {'request': self.request}


class ScheduleListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        schedules = [Schedule(**item) for item in validated_data]
        return Schedule.objects.bulk_create(schedules)


class ScheduleSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Schedule
        fields = ['url', 'id', 'school_class', 'subject', 'teacher', 'weekday', 'lesson_number']
        list_serializer_class = ScheduleListSerializer
        def get_serializer_context(self):
            return {'request': self.request}


class HomeworkListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        homeworks = [Homework(**item) for item in validated_data]
        return Homework.objects.bulk_create(homeworks)


class HomeworkSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Homework
        fields = ['url', 'id', 'description', 'created_at', 'schedule']
        list_serializer_class = HomeworkListSerializer
        def get_serializer_context(self):
            return {'request': self.request}


class GradeListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        grades = [Grade(**item) for item in validated_data]
        return Grade.objects.bulk_create(grades)


class GradeSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Grade
        fields = ['url', 'id', 'student', 'subject', 'value', 'date']
        list_serializer_class = GradeListSerializer
        def get_serializer_context(self):
            return {'request': self.request}


class AttendanceListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        attendance_records = [Attendance(**item) for item in validated_data]
        return Attendance.objects.bulk_create(attendance_records)


class AttendanceSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Attendance
        fields = ['url', 'id', 'student', 'schedule', 'date', 'status']
        list_serializer_class = AttendanceListSerializer
        def get_serializer_context(self):
            return {'request': self.request}