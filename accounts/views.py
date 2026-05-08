from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
from email import message

from django.shortcuts import redirect, render

from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages

# Create your views here.

def home(request):
    return render(request,'auth/home.html')


# login_view

def login_view(request):
    
    if request.method =='POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

       
        
        user = authenticate(username=username,password=password)
        
        if user is None:
            
            messages.error(request,'Username and Password Invalid ')
            return redirect('login')
        
        
        else:
            login(request,user)
            print('loged in ')
            return redirect('home')
            # return HttpResponse("Loged in succeffully")
            
    return render(request,'auth/login.html')
            
                
    

# Register view

def register(request):
    
    if request.method == 'POST':
        
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        
        user = User.objects.filter(username=username)
        
        if user.exists():
            
            messages.error(request,"User Already Exists")
            
            return redirect('register')
        
        
        user = User.objects.create(
            
            username=username,
            email=email
        )
        
        user.set_password(password)
        user.save()
        print(f'user created {user.username}')
        
        
        return redirect('login')
    
    return render(request,'auth/register.html')

        
        
        
# logout 


def logout_view(request):
    
    logout(request)
    
    return redirect('login')