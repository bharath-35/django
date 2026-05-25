from django.shortcuts import render
from .models import Faculty

def add_faculty(request):
    if request.method == "POST":
        Faculty.objects.create(
            fid=request.POST.get("fid"),
            title=request.POST.get("title"),
            name=request.POST.get("name"),
            branch=request.POST.get("branch")
        )

    return render(request, "faculty.html")


def cse_professors(request):
    faculty = Faculty.objects.filter(
        branch__iexact="CSE",
        title__iexact="Professor"
    )
    return render(request, "list.html", {"faculty": faculty})