from django.urls import path
from .views import purchase_view
app_name='enrollments'
urlpatterns=[ path('buy/<int:pk>/', purchase_view, name='buy') ]
