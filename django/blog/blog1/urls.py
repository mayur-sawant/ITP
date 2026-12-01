from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('post/<slug:slug>/', views.post_detail, name='post-detail'),
    path('write/', views.create_post, name='create-post'),
]