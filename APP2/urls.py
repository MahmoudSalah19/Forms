from django.urls import path
from . import views

urlpatterns = [
    path('form2/', views.form2, name='form2'),
]
