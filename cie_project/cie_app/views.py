from django.shortcuts import render
from .models import Student

def add_student(request):
    if request.method == "POST":
        usn = request.POST.get("usn")
        name = request.POST.get("name")
        code = request.POST.get("code")
        cie = request.POST.get("cie")

        Student.objects.create(
            usn=usn,
            name=name,
            code=code,
            cie=cie
        )

    return render(request, "form.html")


def low_cie_students(request):
    students = Student.objects.filter(cie__lt=20)
    return render(request, "display.html", {"students": students})