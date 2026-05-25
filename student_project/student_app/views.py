from django.shortcuts import render
from .models import Student

def add_student(request):
    if request.method == "POST":
        Student.objects.create(
            name=request.POST.get("name"),
            usn=request.POST.get("usn"),
            department=request.POST.get("department"),
            grade=request.POST.get("grade")
        )

    students = Student.objects.all()
    return render(request, "student.html", {"students": students})


def update_grade(request):
    students = []
    if request.method == "POST":
        name = request.POST.get("name")
        new_grade = request.POST.get("grade")

        Student.objects.filter(name__iexact=name).update(grade=new_grade)
        students = Student.objects.filter(name__iexact=name)

    return render(request, "update.html", {"students": students})