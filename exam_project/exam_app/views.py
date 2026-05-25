from django.shortcuts import render
from .models import Student

def add_student(request):
    if request.method == "POST":
        Student.objects.create(
            name=request.POST.get("name"),
            usn=request.POST.get("usn"),
            subject=request.POST.get("subject"),
            grade=request.POST.get("grade")
        )

    return render(request, "student.html")


def o_grade_students(request):
    students = Student.objects.filter(grade="O")
    return render(request, "o_grade.html", {"students": students})