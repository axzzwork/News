from django.shortcuts import render

# Create your views here.

def home(request):
    data = {
        'title': 'Home'
    }
    return render(request, 'main/home.html', data)

def test(request):
    data = {
        'title': 'Test'
    }
    return render(request, 'main/test.html', data)
