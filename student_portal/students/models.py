from django.db import models
from django.contrib.auth.models import User

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    reg_no = models.CharField(max_length=60, blank=True)
    roll_no = models.CharField(max_length=60, blank=True)
    branch = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.user.username
