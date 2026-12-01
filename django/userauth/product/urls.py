from django.urls import path
from . import views 

urlpatterns = [
    path('', views.home, name='home'),     
    path('allproducts/', views.allproducts, name='allproducts'),
    path('addproduct/', views.addproduct, name='addproduct'),

]