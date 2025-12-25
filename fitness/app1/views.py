from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.http import HttpResponse


# Create your views here.
def index(request):
    return render(request,'index.html')
def offer(request):
    return render(request,'offer.html')
def pricelist(request):
    return render(request,'pricelist.html')
def about(request):
    return render(request,'about.html')
def contact(request):
    return render(request,'contact.html')
def personal_training(request):
    return render(request, 'personal_training.html')
def online_collaboration(request):
    return render(request, 'online_collaboration.html')
def dietary_consultation(request):
    return render(request, 'dietary_consultation.html')
def succesful(request):
    return render(request,'succesful.html')

def mycart(request):
    return render(request,'mycart.html')
  # main pagessign and login forms #
def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return HttpResponse("Login successful")
        else:
            return redirect('registaion')

    return render(request, 'login.html')


def registaion(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            return HttpResponse("Username already exists")

        User.objects.create_user(username=username, email=email, password=password)
        return redirect('login')

    return render(request, 'registaion.html')


from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import SignupForm

def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                return render(request, "success.html")  # or redirect
            except Exception as e:
                # Handle any database errors
                messages.error(request, "An error occurred. Please try again.")
        else:
            # Form is invalid - errors will be displayed in template
            pass
    else:
        form = SignupForm()

    return render(request, "signup.html", {'form': form})




