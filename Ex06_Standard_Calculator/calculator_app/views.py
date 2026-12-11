from django.shortcuts import render

def calculator(request):
    return render(request, "calculator_app/calculator.html")
