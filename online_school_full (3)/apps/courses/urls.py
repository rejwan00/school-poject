from django.urls import path
from . import views
app_name='courses'
urlpatterns=[
 path('', views.list_view, name='list'),
 path('mine/', views.my_courses_view, name='my'),
 path('create/', views.create_view, name='create'),
]
