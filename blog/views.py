from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import SignUpForm

def home(request):
    """Library Home page View"""
    return render(request, "blog/home.html")

def dashboard(request):
    """Library Home page View"""
    context = {
        "user": request.user,
        "greeting": "Welcome to your library dashboard"
    }
    return render(request, "blog/dashboard.html", context)

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            # redirect to login
            login(request, user)
            return redirect('dashboard')
    else:
        form = SignUpForm()
        return render(request, 'registration/signup.html', {'form': form})
