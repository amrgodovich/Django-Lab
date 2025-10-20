from django import forms
from .models import Student, Course


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'age', 'dob', 'image']
        widgets = {
            'dob': forms.DateInput(attrs={'type': 'date'}),
        }


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['name']


class EnrollmentForm(forms.Form):
    course = forms.ModelChoiceField(queryset=Course.objects.all(), required=True)
