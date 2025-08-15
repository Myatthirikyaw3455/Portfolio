# myapp/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('myapp/home/', views.HomePage, name='homepage'), 
]

