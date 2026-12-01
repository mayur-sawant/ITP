from django.urls import path

from . import views


urlpatterns = [
	path('', views.home, name='home'),
    path('add/', views.add, name='add'),
    path('edit/<int:bid>/', views.edit, name='edit'),   
    path('remove/<int:bid>/', views.remove, name='remove_book'),
    path('remove/', views.remove, name='remove'),
    path('show/', views.show, name='show')
]
