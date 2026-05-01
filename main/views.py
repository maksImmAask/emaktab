from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from datetime import datetime
from .models import Attendance, Student, Teacher, Schedule, Homework, Grade

def main_view(request):
    return render(request, 'main/index.html')
@login_required
def student_dashboard(request):

    student = get_object_or_404(Student, user=request.user)

    schedule = Schedule.objects.filter(
        school_class=student.school_class
    ).select_related('subject').order_by('weekday', 'lesson_number')

    days_order = {
        1: 'Понедельник',
        2: 'Вторник',
        3: 'Среда',
        4: 'Четверг',
        5: 'Пятница',
        6: 'Суббота',
    }

    lesson_times = {
        1: "08:30 - 09:15",
        2: "09:20 - 10:05",
        3: "10:15 - 11:00",
        4: "11:05 - 11:50",
        5: "12:00 - 12:45",
        6: "12:50 - 13:35",
        7: "13:45 - 14:30",
    }

    for lesson in schedule:
        lesson.time = lesson_times.get(lesson.lesson_number)

    schedule_by_day = {day: [] for day in days_order.values()}

    for lesson in schedule:
        day_name = days_order[lesson.weekday]
        schedule_by_day[day_name].append(lesson)

    homework = Homework.objects.filter(
        schedule__school_class=student.school_class
    ).select_related('schedule', 'schedule__subject').order_by('-created_at')[:10]
    homework_by_day = {day: [] for day in days_order.values()}

    for hw in homework:
        day_name = days_order[hw.schedule.weekday]
        homework_by_day[day_name].append(hw)
    grades = Grade.objects.filter(
        student=student
    ).select_related('subject')
    grades_by_subject = {}

    for g in grades:
        grades_by_subject.setdefault(g.subject.name, []).append({
            'value': g.value,
            'date': g.date
        })
    return render(request, 'student/dashboard.html', {
        'student': student,
        'schedule_by_day': schedule_by_day,
        'homework': homework,
        'grades_by_subject': grades_by_subject,
        'homework_by_day': homework_by_day,       
    })
@login_required
def teacher_dashboard(request):

    teacher = get_object_or_404(Teacher, user=request.user)

    today = datetime.today().isoweekday()

    lessons = Schedule.objects.filter(
        teacher=teacher,
        weekday=today
    ).select_related('school_class', 'subject')

    return render(request, 'teacher/dashboard.html', {
        'teacher': teacher,
        'lessons': lessons
    })
@login_required
def journal_view(request, schedule_id):

    teacher = get_object_or_404(Teacher, user=request.user)
    schedule = get_object_or_404(Schedule, id=schedule_id, teacher=teacher)

    students = Student.objects.filter(
        school_class=schedule.school_class
    )

    if request.method == 'POST':
        for student in students:
            value = request.POST.get(f'grade_{student.id}')

            if value:
                Grade.objects.update_or_create(
                    student=student,
                    subject=schedule.subject,
                    teacher=teacher,
                    defaults={'value': value}
                )

        return redirect('teacher_dashboard')

    return render(request, 'teacher/journal.html', {
        'schedule': schedule,
        'students': students
    })
@login_required
def create_homework(request, schedule_id):

    teacher = get_object_or_404(Teacher, user=request.user)
    schedule = get_object_or_404(Schedule, id=schedule_id, teacher=teacher)

    if request.method == 'POST':
        description = request.POST.get('description')
        file = request.FILES.get('file')

        Homework.objects.create(
            schedule=schedule,
            description=description,
            file=file
        )

        return redirect('teacher_dashboard')

    return render(request, 'teacher/create_homework.html', {
        'schedule': schedule
    })
from django.utils.timezone import now, timedelta

@login_required
def teacher_homework(request):
    teacher = get_object_or_404(Teacher, user=request.user)

    homework = Homework.objects.filter(
        schedule__teacher=teacher
    ).select_related(
        'schedule__subject',
        'schedule__school_class'
    ).order_by('-created_at')

    date = request.GET.get('date')

    if date:
        homework = homework.filter(created_at__date=date)

    return render(request, 'teacher/homework.html', {
        'homework': homework
    })


@login_required
def attendance_view(request, schedule_id):
    teacher = get_object_or_404(Teacher, user=request.user)
    schedule = get_object_or_404(Schedule, id=schedule_id, teacher=teacher)

    students = Student.objects.filter(
        school_class=schedule.school_class
    ).select_related('user')

    today = now().date()

    selected_date = request.GET.get('date')

    if selected_date:
        selected_date = datetime.strptime(selected_date, "%Y-%m-%d").date()

        if selected_date.isoweekday() != schedule.weekday:
            return render(request, 'teacher/attendance.html', {
                'schedule': schedule,
                'students': students,
                'dates': [],
                'attendance_map': {},
                'today': today,
                'selected_date': selected_date,
                'no_lesson': True
            })

        dates = [selected_date]

    else:
        weekday = schedule.weekday

        dates = []
        current = today

        while len(dates) < 5:
            if current.isoweekday() == weekday:
                dates.append(current)
            current -= timedelta(days=1)

        dates = sorted(dates)

    attendance_qs = Attendance.objects.filter(
        schedule=schedule,
        date__in=dates
    )

    attendance_map = {}

    for a in attendance_qs:
        if a.student_id not in attendance_map:
            attendance_map[a.student_id] = {}
        attendance_map[a.student_id][a.date] = a.status

    if request.method == 'POST':
        for student in students:
            status = request.POST.get(f'status_{student.id}')

            if status:
                Attendance.objects.update_or_create(
                    student=student,
                    schedule=schedule,
                    date=today,
                    defaults={'status': status}
                )

        return redirect('teacher_dashboard')

    return render(request, 'teacher/attendance.html', {
        'schedule': schedule,
        'students': students,
        'dates': dates,
        'attendance_map': attendance_map,
        'today': today,
        'selected_date': selected_date,
        'no_lesson': False
    })