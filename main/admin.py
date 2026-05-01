from django.contrib import admin
from .models import (
    SchoolClass, Student, Teacher,
    Subject, ClassSubject,
    Schedule, Homework,
    Grade, Attendance
)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'school_class')
    list_filter = ('school_class',)
    search_fields = ('user__username',)
    autocomplete_fields = ('user',)


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('id', 'user')
    search_fields = ('user__username',)
    autocomplete_fields = ('user',)


class ClassSubjectInline(admin.TabularInline):
    model = ClassSubject
    extra = 1


@admin.register(SchoolClass)
class SchoolClassAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',) 
    inlines = [ClassSubjectInline]


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(ClassSubject)
class ClassSubjectAdmin(admin.ModelAdmin):
    list_display = ('school_class', 'subject')
    list_filter = ('school_class',)
    search_fields = (
        'school_class__name',
        'subject__name'
    )
    autocomplete_fields = ('school_class', 'subject')

@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'school_class', 'subject',
        'teacher', 'weekday', 'lesson_number'
    )
    list_filter = ('school_class', 'weekday', 'teacher')

    search_fields = (
        'school_class__name',
        'subject__name',
        'teacher__user__username'
    )

    autocomplete_fields = ('school_class', 'subject', 'teacher')


@admin.register(Homework)
class HomeworkAdmin(admin.ModelAdmin):
    list_display = ('id', 'schedule', 'created_at')

    search_fields = (
        'schedule__school_class__name',
        'schedule__subject__name'
    )

    autocomplete_fields = ('schedule',)


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'value', 'date')

    search_fields = (
        'student__user__username',
        'subject__name'
    )

    list_filter = ('subject', 'date')
    autocomplete_fields = ('student', 'subject', 'teacher')


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'schedule', 'date', 'status')

    search_fields = (
        'student__user__username',
        'schedule__school_class__name'
    )

    list_filter = ('status', 'date')
    autocomplete_fields = ('student', 'schedule')