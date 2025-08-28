from django.shortcuts import render
from .models import Login
from .forms import LoginForm

def form2(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            # حفظ البيانات في قاعدة البيانات
            data = Login(username=username, password=password)
            data.save()

            # نرجع للـ Home (بتاع APP1 أو الصفحة الرئيسية الموحدة)
            return render(request, 'APP1/home1.html', {'msg': 'Data Saved Successfully'})
    else:
        form = LoginForm()

    return render(request, 'APP2/form2.html', {'form': form})
