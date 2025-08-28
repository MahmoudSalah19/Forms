from django.shortcuts import render
from .models import Login

def home1(request):
    return render(request, 'APP1/home1.html')

def form1(request):
    if request.method == "POST":  
        username = request.POST.get('username')
        password = request.POST.get('password')

        if username and password:  
            data = Login(username=username, password=password)
            data.save()
            return render(request, 'APP1/home1.html', {'msg': 'Data Saved Successfully'})
        else:
            return render(request, 'APP1/form1.html', {'msg': 'Please fill all fields'})
    

    return render(request, 'APP1/form1.html')
