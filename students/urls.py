from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('user/<str:username>/', views.user_profile, name='user_profile'),
    path('article/<int:id>/', views.article_detail, name='article_detail'),
]
