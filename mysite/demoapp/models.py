from django.db import models

# Create your models here.

class Questions(models.Model):
    question_text=models.CharField(max_length=200)
    pub_date=models.DateTimeField('date published')

class StudentInfo(models.Model):
    studentname=models.CharField(max_length=200)
    studentMobileNo=models.CharField(max_length=200)
    studentEmail=models.EmailField(max_length=200)
    studentBranch=models.CharField(max_length=200)
    studentCollegename=models.CharField(max_length=200)

