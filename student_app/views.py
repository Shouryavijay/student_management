from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_app/student_list.html', {'students': students})

def add_student(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        father_name = request.POST.get('father_name')
        grade = request.POST.get('grade')
        roll_no = request.POST.get('roll_no')
        activity = request.POST.get('activity')
        fees_deposited = request.POST.get('fees_deposited') == 'on'

        Student.objects.create(
            name=name,
            father_name=father_name,
            grade=grade,
            roll_no=roll_no,
            activity=activity,
            fees_deposited=fees_deposited
        )
        return redirect('student_list')

    return render(request, 'student_app/add_student.html')

def edit_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        try:
            student.name = request.POST.get('name').strip()
            student.father_name = request.POST.get('father_name').strip()
            student.grade = request.POST.get('grade').strip()
            student.roll_no = int(request.POST.get('roll_no'))
            student.activity = request.POST.get('activity')
            student.fees_deposited = True if request.POST.get('fees_deposited') == 'on' else False
            student.save()
            return redirect('student_list')
        except Exception as e:
            return render(request, 'student_app/edit_student.html', {
                'student': student,
                'activities': ['None', 'Skating', 'Badminton', 'Gymnastics', 'Cricket'],
                'error': f'Error: {e}'
            })

    return render(request, 'student_app/edit_student.html', {
        'student': student,
        'activities': ['None', 'Skating', 'Badminton', 'Gymnastics', 'Cricket']
    })


def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')
