from django.urls import path
from .views import login, profil

urlpatterns =[
    path('login/', login, name='login'),
    path('', profil , name='profil'),
]