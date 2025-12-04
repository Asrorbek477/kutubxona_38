from django.shortcuts import render
from django.http import HttpResponse
def test_view(request):
    return HttpResponse(
        "Bu test uchun djangi viewdan yuborildi!"
    )

students = [
    "Muhammadmuso",
    "Asrorbek",
    "Shoxjahon"
]

def home_view(request):
    data = {'students': students}
    return render(request, 'home.html',context=data)

def student_view(request):
    data = {'students': students}
    return render(request, 'student.html',context=data)