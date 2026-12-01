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

def login(request):
    un = request.POST.get("username")
    pw = request.POST.get("password")

    if un == "user" and pw == "pass":
        return render(request,"home.html", {
            "status": request.method == "POST",
            "username1": un,
            "password1": pw,
            "message": "Login successful"
        })

    else:
        return render(request,"home.html")
   

def calculator(request):
    if request.method == "POST":
        num1 = request.POST.get("num1") 
        fact = 1
        if num1:
            for i in range(1, num1 + 1):
                fact *= i
        else:
            num1 = 0
            fact = 1
        return render(request,"calculator.html", {"status": request.method == "POST",
                "num1": num1,
                "fact": fact})

    else:
        return render(request,"calculator.html"
        )

def marks(request):
    un = request.POST.get("username")
    pw = request.POST.get("password")

    maths = 88
    science = 90
    return render(request,"marks.html", {"status": request.method == "POST","username": un, "maths": maths, "science": science} )