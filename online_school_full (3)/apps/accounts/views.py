from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from .forms import RegisterForm
from .models import User
def register_view(request):
    if request.method=='POST':
        form=RegisterForm(request.POST)
        if form.is_valid():
            User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password'],
                role=form.cleaned_data['role'])
            messages.success(request,'Account created.')
            return redirect('accounts:login')
    else: form=RegisterForm()
    return render(request,'accounts/register.html',{'form':form})
def login_view(request):
    form=AuthenticationForm(request,data=request.POST or None)
    if request.method=='POST' and form.is_valid():
        login(request,form.get_user()); return redirect('/')
    return render(request,'accounts/login.html',{'form':form})
def logout_view(request):
    logout(request); return redirect('/')
