from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Course, Department
from .forms import CourseForm
@login_required
def list_view(request):
    qs=Course.objects.filter(status='PUBLISHED').select_related('department','owner').order_by('-created_at')
    dept=request.GET.get('department')
    if dept: qs=qs.filter(department__slug=dept)
    page=Paginator(qs,10).get_page(request.GET.get('page'))
    departments=Department.objects.all()
    return render(request,'courses/course_list.html',{'page':page,'departments':departments,'selected':dept})
@login_required
def my_courses_view(request):
    qs=Course.objects.filter(owner=request.user)
    return render(request,'courses/my_courses.html',{'courses':qs})
@login_required
def create_view(request):
    if request.method=='POST':
        form=CourseForm(request.POST)
        if form.is_valid():
            obj=form.save(commit=False); obj.owner=request.user; obj.save()
            messages.success(request,'Course created'); return redirect('courses:my')
    else: form=CourseForm()
    return render(request,'courses/course_form.html',{'form':form})
