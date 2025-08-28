from django.urls import path
from . import views

urlpatterns = [
    path('', views.home1, name='home1'),
    path('form1/', views.form1, name='form1')]