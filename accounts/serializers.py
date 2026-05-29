from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Profile
from main.models import Student, Teacher


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
    role = serializers.ChoiceField(choices=['student', 'teacher', 'admin'])
    school_class = serializers.CharField(required=False, allow_blank=True)

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password']
        )

        profile = Profile.objects.create(
            user=user,
            role=validated_data['role']
        )

        if profile.role == 'student':
            Student.objects.create(
                user=user,
                school_class=validated_data.get('school_class')
            )
        else:
            Teacher.objects.create(user=user)

        return user