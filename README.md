# Ex02 Django ORM Web Application
## Date: 08-12-2026

## AIM
To develop a Django Application to store and retrieve data from a Vehicle Service Database platform using Object Relational Mapping(ORM).

## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Detect changes and create migration files that describe how to modify the database schema

### STEP 5:
Execute the migration files and update the database schema to match your Django models

### STEP 6:
Create a superuser with full access rights to all models and data through the admin interface.

### STEP 7:
Apply the migration files of the created app to the database

### STEP 8:
Execute Django admin using localhost and create details for 10 entries

## PROGRAM
~~~

modals.py

from django.db import models

class CourseRegistration(models.Model):
    student_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone_number = models.CharField(max_length=15)
    course_name = models.CharField(max_length=100)
    registration_date = models.DateField()

    def __str__(self):
        return self.student_name

admin.py

from django.contrib import admin
from .models import CourseRegistration

admin.site.register(CourseRegistration)

~~~

## OUTPUT
![alt text](<Screenshot 2026-12-08 182422.png>)


## RESULT
Thus the program for creating vehicle service Database using ORM hss been executed successfully.
