from rest_framework import serializers
from .models import *


class SchoolClassListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        classes = [SchoolClass(**item) for item in validated_data]
        return SchoolClass.objects.bulk_create(classes)


class SchoolClassSerializer(serializers.ModelSerializer):

    def validate_name(self, value):
        if len(value.strip()) < 2:
            raise serializers.ValidationError(
                "Название класса слишком короткое"
            )
        return value

    class Meta:
        model = SchoolClass
        fields = '__all__'
        list_serializer_class = SchoolClassListSerializer


class StudentListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        students = [Student(**item) for item in validated_data]
        return Student.objects.bulk_create(students)


class StudentSerializer(serializers.ModelSerializer):

    def validate(self, attrs):
        user = attrs.get('user')

        if self.instance is None and Student.objects.filter(user=user).exists():
            raise serializers.ValidationError(
                "Этот пользователь уже является учеником"
            )

        return attrs

    class Meta:
        model = Student
        fields = '__all__'
        list_serializer_class = StudentListSerializer


class TeacherListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        teachers = [Teacher(**item) for item in validated_data]
        return Teacher.objects.bulk_create(teachers)


class TeacherSerializer(serializers.ModelSerializer):

    def validate(self, attrs):
        user = attrs.get('user')

        if self.instance is None and Teacher.objects.filter(user=user).exists():
            raise serializers.ValidationError(
                "Этот пользователь уже является учителем"
            )

        return attrs

    class Meta:
        model = Teacher
        fields = '__all__'
        list_serializer_class = TeacherListSerializer


class SubjectListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        subjects = [Subject(**item) for item in validated_data]
        return Subject.objects.bulk_create(subjects)


class SubjectSerializer(serializers.ModelSerializer):

    def validate_name(self, value):
        if len(value.strip()) < 2:
            raise serializers.ValidationError(
                "Название предмета слишком короткое"
            )
        return value

    class Meta:
        model = Subject
        fields = '__all__'
        list_serializer_class = SubjectListSerializer


class ScheduleListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        schedules = [Schedule(**item) for item in validated_data]
        return Schedule.objects.bulk_create(schedules)


class ScheduleSerializer(serializers.ModelSerializer):

    def validate_weekday(self, value):
        if value not in [1, 2, 3, 4, 5, 6]:
            raise serializers.ValidationError(
                "День недели должен быть от 1 до 6"
            )
        return value

    def validate_lesson_number(self, value):
        if value < 1 or value > 10:
            raise serializers.ValidationError(
                "Номер урока должен быть от 1 до 10"
            )
        return value

    class Meta:
        model = Schedule
        fields = '__all__'
        list_serializer_class = ScheduleListSerializer


class HomeworkListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        homeworks = [Homework(**item) for item in validated_data]
        return Homework.objects.bulk_create(homeworks)


class HomeworkSerializer(serializers.ModelSerializer):

    def validate_description(self, value):
        if len(value.strip()) < 5:
            raise serializers.ValidationError(
                "Описание домашнего задания слишком короткое"
            )
        return value

    class Meta:
        model = Homework
        fields = '__all__'
        list_serializer_class = HomeworkListSerializer


class GradeListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        grades = [Grade(**item) for item in validated_data]
        return Grade.objects.bulk_create(grades)


class GradeSerializer(serializers.ModelSerializer):

    def validate_value(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError(
                "Оценка должна быть от 1 до 5"
            )
        return value

    class Meta:
        model = Grade
        fields = '__all__'
        list_serializer_class = GradeListSerializer


class AttendanceListSerializer(serializers.ListSerializer):
    def create(self, validated_data):
        attendance_records = [Attendance(**item) for item in validated_data]
        return Attendance.objects.bulk_create(attendance_records)


class AttendanceSerializer(serializers.ModelSerializer):

    def validate_status(self, value):
        allowed_statuses = [
            'present',
            'absent',
            'late'
        ]

        if value not in allowed_statuses:
            raise serializers.ValidationError(
                "Недопустимый статус посещаемости"
            )

        return value

    class Meta:
        model = Attendance
        fields = '__all__'
        list_serializer_class = AttendanceListSerializer