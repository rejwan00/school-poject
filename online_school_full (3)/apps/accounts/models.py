from django.contrib.auth.models import AbstractUser
from django.db import models
class User(AbstractUser):
    class Roles(models.TextChoices):
        STUDENT='STUDENT','Student'
        TEACHER='TEACHER','Teacher'
        ADMIN='ADMIN','Admin'
    role=models.CharField(max_length=10,choices=Roles.choices,default=Roles.STUDENT)
    is_email_verified=models.BooleanField(default=False)
    @property
    def is_teacher(self): return self.role==self.Roles.TEACHER
    @property
    def is_student(self): return self.role==self.Roles.STUDENT
