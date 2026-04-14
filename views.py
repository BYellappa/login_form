from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.contrib.auth.decorators import login_required
from testapp.forms import sign

# Create your views here.
def home(request):
    return render(request,'home.html')



@login_required
def java(request):
    return render(request,'java.html')




@login_required
def python(request):
    return render(request,'python.html')



@login_required
def aptitude(request):
    return render(request,'aptitude.html')


def logout(request):
    return render(request,'logout.html')



def signup_view(request):
    form = sign()
    if request.method == 'POST':
        form = sign(request.POST)
        if form.is_valid():
               user = form.save()
        user.set_password(user.password)#To hash password
        user.save()
        return HttpResponseRedirect('/accounts/login')
         

         
    return render(request, 'signup.html', {'form': form})
    