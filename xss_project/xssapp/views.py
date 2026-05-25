from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def vulnerable(request):
    name = request.GET.get('name')
    return render(request, 'vulnerable.html', {'name': name})

def secure(request):
    name = request.GET.get('name')
    return render(request, 'secure.html', {'name': name})