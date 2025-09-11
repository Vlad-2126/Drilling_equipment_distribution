from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("<h1>Test Text</h1>")

# def about(request):
#     return HttpResponse("<h4>About us</h4>")

def test_page(request):
    return render(request, 'pages/index.html')