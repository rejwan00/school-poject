from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apps.courses.models import Course
from .models import Enrollment, Payment
@login_required
def purchase_view(request, pk):
    course=get_object_or_404(Course, pk=pk, status='PUBLISHED')
    Enrollment.objects.get_or_create(student=request.user, course=course)
    Payment.objects.create(enrollment=Enrollment.objects.last(), amount=course.price)
    messages.success(request,'Enrolled')
    return redirect('courses:list')
