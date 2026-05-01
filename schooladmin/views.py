from datetime import date
from django.db.models import Count
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from accounts.models import Profile

from main.models import Attendance, ClassSubject, Grade, Homework, SchoolClass, Student, Teacher, Subject, Schedule


def is_admin(user):
    return hasattr(user, 'profile') and user.profile.role == 'admin'


@login_required
def admin_dashboard(request):
    if not is_admin(request.user):
        return redirect('main')

    return render(request, 'admin/dashboard.html', {
        'classes': SchoolClass.objects.all(),
        'students': Student.objects.select_related('user', 'school_class'),
        'teachers': Teacher.objects.select_related('user'),
        'subjects': Subject.objects.all(),
        'schedules': Schedule.objects.select_related('school_class', 'subject', 'teacher')
    })



@login_required
def class_create(request):
    if request.method == 'POST':
        SchoolClass.objects.create(name=request.POST.get('name'))
        return redirect('admin_dashboard')
    return render(request, 'admin/class_form.html')


@login_required
def class_update(request, pk):
    obj = get_object_or_404(SchoolClass, pk=pk)
    if request.method == 'POST':
        obj.name = request.POST.get('name')
        obj.save()
        return redirect('admin_dashboard')
    return render(request, 'admin/class_form.html', {'obj': obj})


@login_required
def class_delete(request, pk):
    get_object_or_404(SchoolClass, pk=pk).delete()
    return redirect('admin_dashboard')


@login_required
def subject_create(request):
    if request.method == 'POST':
        Subject.objects.create(name=request.POST.get('name'))
        return redirect('admin_dashboard')
    return render(request, 'admin/subject_form.html')


@login_required
def subject_update(request, pk):
    obj = get_object_or_404(Subject, pk=pk)
    if request.method == 'POST':
        obj.name = request.POST.get('name')
        obj.save()
        return redirect('admin_dashboard')
    return render(request, 'admin/subject_form.html', {'obj': obj})


@login_required
def subject_delete(request, pk):
    get_object_or_404(Subject, pk=pk).delete()
    return redirect('admin_dashboard')


@login_required
def teacher_create(request):
    if not is_admin(request.user):
        return redirect('main')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = User.objects.create_user(
            username=username,
            password=password
        )

        profile, _ = Profile.objects.get_or_create(user=user)
        profile.role = 'teacher'
        profile.save()

        Teacher.objects.create(user=user)

        return redirect('admin_dashboard')

    return render(request, 'admin/teacher_form.html')


@login_required
def teacher_update(request, pk):
    if not is_admin(request.user):
        return redirect('main')

    teacher = get_object_or_404(Teacher, pk=pk)

    if request.method == 'POST':
        teacher.user.username = request.POST.get('username')
        teacher.user.save()
        return redirect('admin_dashboard')

    return render(request, 'admin/teacher_form.html', {
        'obj': teacher
    })


@login_required
def teacher_delete(request, pk):
    if not is_admin(request.user):
        return redirect('main')

    teacher = get_object_or_404(Teacher, pk=pk)
    teacher.user.delete()
    return redirect('admin_dashboard')

@login_required
def student_create(request):
    classes = SchoolClass.objects.all()

    if request.method == 'POST':
        user = User.objects.create_user(
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )
        Student.objects.create(
            user=user,
            school_class_id=request.POST.get('class_id')
        )
        return redirect('admin_dashboard')

    return render(request, 'admin/student_form.html', {'classes': classes})


@login_required
def student_update(request, pk):
    obj = get_object_or_404(Student, pk=pk)
    classes = SchoolClass.objects.all()

    if request.method == 'POST':
        obj.school_class_id = request.POST.get('class_id')
        obj.save()
        return redirect('admin_dashboard')

    return render(request, 'admin/student_form.html', {
        'obj': obj,
        'classes': classes
    })


@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    student.user.delete()
    return redirect('admin_dashboard')

@login_required
def admin_classes(request):
    if not is_admin(request.user):
        return redirect('main')

    return render(request, 'admin/classes.html', {
        'classes': SchoolClass.objects.all()
    })

@login_required
def admin_students(request):
    if not is_admin(request.user):
        return redirect('main')

    students = Student.objects.select_related('user', 'school_class')
    classes = SchoolClass.objects.all()

    class_id = request.GET.get('class')
    if class_id:
        students = students.filter(school_class_id=class_id)

    search = request.GET.get('search')
    if search:
        students = students.filter(user__username__icontains=search)

    return render(request, 'admin/students.html', {
        'students': students,
        'classes': classes
    })

@login_required
def admin_teachers(request):
    if not is_admin(request.user):
        return redirect('main')

    return render(request, 'admin/teachers.html', {
        'teachers': Teacher.objects.select_related('user')
    })


@login_required
def admin_subjects(request):
    if not is_admin(request.user):
        return redirect('main')

    return render(request, 'admin/subjects.html', {
        'subjects': Subject.objects.all()
    })
from django.utils.dateparse import parse_date
from django.utils.timezone import now

@login_required
def admin_attendance_today(request):
    if not is_admin(request.user):
        return redirect('main')

    attendance = Attendance.objects.select_related(
        'student__user',
        'student__school_class',
        'schedule__subject'
    )

    search = request.GET.get('search')
    class_id = request.GET.get('class')
    date = request.GET.get('date')

    if date:
        attendance = attendance.filter(date=date)
    else:
        if not search and not class_id:
            attendance = attendance.filter(date=now().date())

    if search:
        attendance = attendance.filter(student__user__username__icontains=search)

    if class_id:
        attendance = attendance.filter(student__school_class_id=class_id)

    stats = {
        'present': attendance.filter(status='present').count(),
        'absent': attendance.filter(status='absent').count(),
        'late': attendance.filter(status='late').count(),
    }

    classes = SchoolClass.objects.all()

    return render(request, 'admin/attendance_today.html', {
        'attendance': attendance,
        'stats': stats,
        'classes': classes
    })
@login_required
def admin_schedule(request):
    if not is_admin(request.user):
        return redirect('main')

    schedule = Schedule.objects.select_related(
        'school_class', 'subject', 'teacher__user'
    )

    return render(request, 'admin/schedule.html', {
        'schedule': schedule
    })
@login_required
def admin_homework(request):
    if not is_admin(request.user):
        return redirect('main')

    homework = Homework.objects.select_related(
        'schedule__subject',
        'schedule__school_class'
    )

    class_id = request.GET.get('class')
    subject_id = request.GET.get('subject')
    search = request.GET.get('search')
    date = request.GET.get('date')

    if date:
        homework = homework.filter(created_at__date=date)

    if class_id:
        homework = homework.filter(schedule__school_class_id=class_id)

    if subject_id:
        homework = homework.filter(schedule__subject_id=subject_id)

    if search:
        homework = homework.filter(description__icontains=search)

    classes = SchoolClass.objects.all()
    subjects = Subject.objects.all()

    return render(request, 'admin/homework.html', {
        'homework': homework,
        'classes': classes,
        'subjects': subjects,
    })
@login_required
def admin_class_subjects(request):
    if not is_admin(request.user):
        return redirect('main')

    data = ClassSubject.objects.select_related('school_class', 'subject')

    return render(request, 'admin/class_subjects.html', {
        'data': data
    })
@login_required
def admin_grades(request):
    if not is_admin(request.user):
        return redirect('main')

    grades = Grade.objects.select_related(
        'student__user', 'subject', 'teacher__user'
    )

    return render(request, 'admin/grades.html', {
        'grades': grades
    })

@login_required
def class_subject_create(request):
    classes = SchoolClass.objects.all()
    subjects = Subject.objects.all()

    if request.method == 'POST':
        ClassSubject.objects.create(
            school_class_id=request.POST.get('class_id'),
            subject_id=request.POST.get('subject_id')
        )
        return redirect('admin_class_subjects')

    return render(request, 'admin/class_subject_form.html', {
        'classes': classes,
        'subjects': subjects
    })


@login_required
def class_subject_update(request, pk):
    obj = get_object_or_404(ClassSubject, pk=pk)
    classes = SchoolClass.objects.all()
    subjects = Subject.objects.all()

    if request.method == 'POST':
        obj.school_class_id = request.POST.get('class_id')
        obj.subject_id = request.POST.get('subject_id')
        obj.save()
        return redirect('admin_class_subjects')

    return render(request, 'admin/class_subject_form.html', {
        'obj': obj,
        'classes': classes,
        'subjects': subjects
    })


@login_required
def class_subject_delete(request, pk):
    get_object_or_404(ClassSubject, pk=pk).delete()
    return redirect('admin_class_subjects')

@login_required
def schedule_create(request):
    classes = SchoolClass.objects.all()
    subjects = Subject.objects.all()
    teachers = Teacher.objects.all()

    if request.method == 'POST':
        Schedule.objects.create(
            school_class_id=request.POST.get('class_id'),
            subject_id=request.POST.get('subject_id'),
            teacher_id=request.POST.get('teacher_id'),
            weekday=request.POST.get('weekday'),
            lesson_number=request.POST.get('lesson_number')
        )
        return redirect('admin_schedule')

    return render(request, 'admin/schedule_form.html', {
        'classes': classes,
        'subjects': subjects,
        'teachers': teachers
    })


@login_required
def schedule_update(request, pk):
    obj = get_object_or_404(Schedule, pk=pk)
    classes = SchoolClass.objects.all()
    subjects = Subject.objects.all()
    teachers = Teacher.objects.all()

    if request.method == 'POST':
        obj.school_class_id = request.POST.get('class_id')
        obj.subject_id = request.POST.get('subject_id')
        obj.teacher_id = request.POST.get('teacher_id')
        obj.weekday = request.POST.get('weekday')
        obj.lesson_number = request.POST.get('lesson_number')
        obj.save()
        return redirect('admin_schedule')

    return render(request, 'admin/schedule_form.html', {
        'obj': obj,
        'classes': classes,
        'subjects': subjects,
        'teachers': teachers
    })


@login_required
def schedule_delete(request, pk):
    get_object_or_404(Schedule, pk=pk).delete()
    return redirect('admin_schedule')

@login_required
def homework_create(request):
    schedules = Schedule.objects.all()

    if request.method == 'POST':
        Homework.objects.create(
            schedule_id=request.POST.get('schedule_id'),
            description=request.POST.get('description'),
            file=request.FILES.get('file')
        )
        return redirect('admin_homework')

    return render(request, 'admin/homework_form.html', {
        'schedules': schedules
    })

@login_required
def homework_update(request, pk):
    obj = get_object_or_404(Homework, pk=pk)
    schedules = Schedule.objects.all()

    if request.method == 'POST':
        obj.schedule_id = request.POST.get('schedule_id')
        obj.description = request.POST.get('description')

        if request.FILES.get('file'):
            obj.file = request.FILES.get('file')

        obj.save()
        return redirect('admin_homework')

    return render(request, 'admin/homework_form.html', {
        'obj': obj,
        'schedules': schedules
    })
@login_required
def homework_delete(request, pk):
    get_object_or_404(Homework, pk=pk).delete()
    return redirect('admin_homework')

@login_required
def grade_create(request):
    students = Student.objects.all()
    subjects = Subject.objects.all()
    teachers = Teacher.objects.all()

    if request.method == 'POST':
        Grade.objects.create(
            student_id=request.POST.get('student_id'),
            subject_id=request.POST.get('subject_id'),
            teacher_id=request.POST.get('teacher_id'),
            value=request.POST.get('value')
        )
        return redirect('admin_grades')

    return render(request, 'admin/grade_form.html', {
        'students': students,
        'subjects': subjects,
        'teachers': teachers
    })


@login_required
def grade_update(request, pk):
    obj = get_object_or_404(Grade, pk=pk)
    students = Student.objects.all()
    subjects = Subject.objects.all()
    teachers = Teacher.objects.all()

    if request.method == 'POST':
        obj.student_id = request.POST.get('student_id')
        obj.subject_id = request.POST.get('subject_id')
        obj.teacher_id = request.POST.get('teacher_id')
        obj.value = request.POST.get('value')
        obj.save()
        return redirect('admin_grades')

    return render(request, 'admin/grade_form.html', {
        'obj': obj,
        'students': students,
        'subjects': subjects,
        'teachers': teachers
    })


@login_required
def grade_delete(request, pk):
    get_object_or_404(Grade, pk=pk).delete()
    return redirect('admin_grades')