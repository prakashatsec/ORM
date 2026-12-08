from django.db import models

class CourseRegistration(models.Model):
    student_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone_number = models.CharField(max_length=15)
    course_name = models.CharField(max_length=100)
    registration_date = models.DateField()

    def __str__(self):
        return self.student_name