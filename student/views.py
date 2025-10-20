from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Course
from .forms import StudentForm, CourseForm, EnrollmentForm

# Create your views here.
def student_index(request):
    students = Student.objects.all()
    courses = Course.objects.all()
    return render(request, 'student/index.html', {"students": students, "courses": courses})

def select_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    # enrollment form: limit queryset to courses not already enrolled
    form = EnrollmentForm()
    form.fields['course'].queryset = Course.objects.exclude(id__in=student.course_set.values_list('id', flat=True))
    all_courses = Course.objects.all()
    return render(request, 'student/detail.html', {"student": student, "form": form, "all_courses": all_courses})


def add_course_to_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == 'POST':
        form = EnrollmentForm(request.POST)
        form.fields['course'].queryset = Course.objects.exclude(id__in=student.course_set.values_list('id', flat=True))
        if form.is_valid():
            course = form.cleaned_data['course']
            course.students.add(student)
        else:
            # fallback for legacy manual select named 'course_id'
            course_id = request.POST.get('course_id')
            if course_id:
                try:
                    course = Course.objects.get(id=course_id)
                    course.students.add(student)
                except Course.DoesNotExist:
                    pass
    return redirect('student_detail', student_id=student.id)


def remove_course_from_student(request, student_id, course_id):
    student = get_object_or_404(Student, id=student_id)
    course = get_object_or_404(Course, id=course_id)
    if request.method == 'POST':
        course.students.remove(student)
    return redirect('student_detail', student_id=student.id)


def course_list(request):
    courses = Course.objects.all()
    return render(request, 'student/course_list.html', {"courses": courses})


def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    return render(request, 'student/course_detail.html', {"course": course})


def course_create(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('courses')
    else:
        form = CourseForm()
    return render(request, 'student/course_create.html', {"form": form})


def course_update(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            return redirect('course_detail', course_id=course.id)
    else:
        form = CourseForm(instance=course)
    return render(request, 'student/course_update.html', {"form": form, "course": course})


def course_delete(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    if request.method == 'POST':
        course.delete()
        return redirect('courses')
    # fallback: redirect to courses
    return redirect('courses')

def update_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_detail', student_id=student.id)
        else:
            # fallback: handle legacy/manual POST payload
            name = request.POST.get('name')
            if name:
                student.name = name or student.name
                age_val = request.POST.get('age')
                student.age = int(age_val) if age_val not in (None, "") else None
                dob_val = request.POST.get('dob')
                student.dob = dob_val if dob_val not in (None, "") else student.dob
                if 'image' in request.FILES:
                    student.image = request.FILES['image']
                student.save()
                return redirect('student_detail', student_id=student.id)
    else:
        form = StudentForm(instance=student)
    return render(request, 'student/update.html', {"form": form, "student": student})

def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    student.delete()
    return redirect('students')

def create_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            student = form.save()
            return redirect('student_detail', student_id=student.id)
        else:
            # fallback: support legacy/manual POST payloads (name, age, dob, image)
            name = request.POST.get('name')
            if name:
                age_val = request.POST.get('age')
                age = int(age_val) if age_val not in (None, "") else None
                dob_val = request.POST.get('dob')
                dob = dob_val if dob_val not in (None, "") else None
                image = request.FILES.get('image') if 'image' in request.FILES else None
                student = Student(name=name, age=age, dob=dob, image=image)
                student.save()
                return redirect('student_detail', student_id=student.id)
    else:
        form = StudentForm()
    return render(request, 'student/create.html', {"form": form})