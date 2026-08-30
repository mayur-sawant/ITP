from django.http import HttpResponse
from django.shortcuts import redirect

def welcome(request):
    file = "<style>body { background-color: lightblue; }" \
    ".h1{align='center'}" \
    "</style>" \
    "<h1 align='center'>Hello</h1>" \
    "<body>Enter Your details</body>" \
    "<form>" \
    "<input type='text' align = 'center'>" \
    "<input type ='submit' align = 'center' action='about'>"
    "</form>"
    "<a href='about'>about</a>"

    return HttpResponse(file)
    

def about(request):
    ab = "<h1>this is about</h1>"
    return HttpResponse(ab)