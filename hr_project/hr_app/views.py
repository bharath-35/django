from django.shortcuts import render
from .models import Employee

def add_employee(request):

    if request.method == "POST":
        Employee.objects.create(
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            phone=request.POST.get("phone"),
            hire_date=request.POST.get("date"),
            job=request.POST.get("job"),
            salary=request.POST.get("salary")
        )

    return render(request, "employee.html")


def high_salary(request):
    employees = Employee.objects.filter(salary__gt=50000)
    return render(request, "list.html", {"employees": employees})