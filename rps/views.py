from django.shortcuts import render

def Home(request):
    return render(request,'rps/index.html')

# Create your views here.
