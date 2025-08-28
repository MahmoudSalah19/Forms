from django.shortcuts import render, redirect
from .models import Login
from .forms import LoginForm

def form3(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')  # أو أي صفحة نجاح
    else:
        form = LoginForm()

    return render(request, 'APP3/form3.html', {'lf': form})
