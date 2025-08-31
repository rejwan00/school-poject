from django.db import models
from django.conf import settings
from apps.courses.models import Course
class Enrollment(models.Model):
    student=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    course=models.ForeignKey(Course,on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)
class Payment(models.Model):
    enrollment=models.OneToOneField(Enrollment,on_delete=models.CASCADE)
    amount=models.DecimalField(max_digits=8,decimal_places=2)
    created_at=models.DateTimeField(auto_now_add=True)
