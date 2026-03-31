from django.http import HttpResponse
from django.shortcuts import render

def hello_view(request):
    return HttpResponse("hello, world!")

def quote_view(request):
    context = {
        "quote": "Believe in yourself. Everyday is a chance to grow"
    }
    return render(request, "quote.html", context)

def about_view(request):
    return render(request, "about.html")
# Create your views here.
