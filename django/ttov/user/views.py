from django.shortcuts import render

# Create your views here.


def home(request):
    return render(request,"home.html")

def register(request):
    un = request.POST.get("username")
    em = request.POST.get("email")
    pw = request.POST.get("password")
    return render(request,"register.html", {
        "status": request.method == "POST",
        "username1": un,
        "email1": em,
        "password1": pw,
    })

def calculator(request):
    num1 = request.POST.get("num1") 
    num2 = request.POST.get("num2")
    calculation = request.POST.get("cal")
    result = None
    if num1 is not None and num2 is not None:
        if calculation == "add":
            result = float(num1) + float(num2)
        elif calculation == "subtract":
            result = float(num1) - float(num2)
        elif calculation == "multiply":
            result = float(num1) * float(num2)
        elif calculation == "divide":
            if float(num2) != 0:
                result = float(num1) / float(num2)
    return render(request,"calculator.html", {
        "num1": num1,
        
        "num2": num2,
        "result": result
    })

def userinfo(request):
    un = request.POST.get("username")
    em = request.POST.get("email")
    pw = request.POST.get("password")
    return render(request,"userinfo.html", {"username": un, "email": em, "password": pw} )