from django.shortcuts import render
from .models import Student

def add_student(request):
    if request.method == "POST":
        fee = request.POST.get("fee")

        Student.objects.create(
            name=request.POST.get("name"),
            usn=request.POST.get("usn"),
            semester=request.POST.get("semester"),
            fee_paid=True if fee == "on" else False
        )

    return render(request, "student.html")


def student_list(request):
    students = Student.objects.all()
    return render(request, "list.html", {"students": students})


def delete_unpaid(request):
    Student.objects.filter(fee_paid=False).delete()
    students = Student.objects.all()
    return render(request, "list.html", {"students": students})