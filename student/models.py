from django.db import models

# Create your models here.
class Student(models.Model):
    def __str__(self):
        return self.name
    name=models.CharField(max_length=25)
    age=models.IntegerField(null=True, blank=True)
    image=models.FileField(upload_to='student/', null=True, blank=True)
    dob=models.DateField(null=True, blank=True)

class Course(models.Model):
    def __str__(self):
        return self.name
    name=models.CharField(max_length=20)
    students=models.ManyToManyField(Student)