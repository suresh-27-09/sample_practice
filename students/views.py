from django.shortcuts import render
from .models import Student
from django.http import JsonResponse

def all_student(request):
    data = list(Student.objects.values())
    return JsonResponse({"students":data})
def sample(request):
    data = Student.objects.filter(name='SURESH S')
    return render(request,"sample.html",{'data':data})
