from django.urls import path
from . import views


urlpatterns = [
    path('',views.home,name="home"),
    path('register/',views.register,name="register"),
    path('calculator/',views.calculator,name="calculator"),
    path('register/',views.register,name="register"),
    path('userinfo/',views.userinfo,name="userinfo")
]

