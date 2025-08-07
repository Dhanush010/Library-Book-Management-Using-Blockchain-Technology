from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('register student', views.regstudent, name='regstudent'),
    path('return', views.returnbook, name='return'),
    path('lending', views.lending, name='lending'),
    path('book', views.book, name='book'),
    path('login', views.login, name='login'),
    path('search', views.search, name='search'),
]
