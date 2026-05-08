from django.urls import path
from .views import login_view,register,home,logout_view



urlpatterns = [
    
    
    path('',login_view , name='login'),
    path('home/', home, name='home'),
    path('logout/',logout_view , name='logout'),
    path('register/',register, name='register')
]
