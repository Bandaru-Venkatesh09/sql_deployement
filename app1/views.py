from django.shortcuts import render,redirect
from app1.models import students
from app1.form import std_form

def details(request):
    data=students.objects.all()
    context={
        'data':data
    }
    return render(request,'home.html',context)

def new_std(request):
    form=std_form()
    if request.method=='POST':
        form=std_form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form=std_form()
    context={
        'form':form
    }
    return render(request,'std_form.html',context)
