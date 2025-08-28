from django.contrib import admin
from django.urls import path
from APP1 import views as app1_views
from APP2 import views as app2_views
from APP3 import views as app3_views

urlpatterns = [
    path('admin/', admin.site.urls),  
    path('', app1_views.home1, name='home'),
    path('form1/', app1_views.form1, name='form1'),
    path('form2/', app2_views.form2, name='form2'),
    path('form3/', app3_views.form3, name='form3'),
]
