# students/views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import UserRegistrationForm, StudentProfileForm
from .models import Student

# Root landing page (index)
def index(request):
    # same as 'home' in earlier examples — login box displayed here
    ctx = {
        'hero_title': 'Welcome to Student Portal',
        'hero_sub': 'Login with roll no and password to view your dashboard.'
    }
    return render(request, 'students/index.html', ctx)

# alternate name for index (some urls may point to home)
def home(request):
    return index(request)

# About page
def about(request):
    cards = [
        {'title': 'Personal Details', 'body': 'Name, DOB, contact (demo)'},
        {'title': 'Academic Details', 'body': 'Roll no, Reg no, Branch'},
        {'title': 'Attendance', 'body': 'Subject-wise overview'}
    ]
    timeline = [
        {'year': '2024', 'text': 'Joined portal'},
        {'year': '2025', 'text': 'First semester complete'},
    ]
    return render(request, 'students/about.html', {'cards': cards, 'timeline': timeline})

# Marks page
def marks(request):
    subjects = [
        {'name': 'Mathematics', 'att': 75, 'marks': 72},
        {'name': 'Programming', 'att': 82, 'marks': 80},
        {'name': 'Physics', 'att': 68, 'marks': 65},
    ]
    overall_att = round(sum(s['att'] for s in subjects) / len(subjects))
    return render(request, 'students/marks.html', {'subjects': subjects, 'overall_att': overall_att})

# Details / Profile page (you can make it login_required if you want)
@login_required
def details(request):
    try:
        profile = request.user.student
    except Student.DoesNotExist:
        # create an empty profile so template doesn't break
        profile = Student.objects.create(user=request.user)
    quick_links = ['Attendance', 'Marks', 'Edit Profile']
    return render(request, 'students/details.html', {'profile': profile, 'links': quick_links})

# Dashboard alias (some links may point to /dashboard/)
@login_required
def dashboard(request):
    # demo subjects (you may query DB here)
    subjects = [
        {'name': 'Mathematics', 'att': 75, 'marks': 72},
        {'name': 'Programming', 'att': 82, 'marks': 80},
    ]
    # ensure profile exists
    try:
        profile = request.user.student
    except Student.DoesNotExist:
        profile = Student.objects.create(user=request.user)
    return render(request, 'students/dashboard.html', {'student': profile, 'subjects': subjects})

# Simple login view (POST checks credentials)
def user_login(request):
    if request.user.is_authenticated:
        return redirect('students:details')
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            next_url = request.GET.get('next') or request.POST.get('next') or 'students:details'
            return redirect(next_url)
        messages.error(request, 'Invalid username or password')
    return render(request, 'students/login.html')

# Logout
def user_logout(request):
    logout(request)
    return redirect('students:index')

# Register (user + profile)
def register(request):
    if request.method == 'POST':
        uform = UserRegistrationForm(request.POST)
        pform = StudentProfileForm(request.POST)
        if uform.is_valid() and pform.is_valid():
            user = uform.save(commit=False)
            user.set_password(uform.cleaned_data['password'])
            user.save()
            profile = pform.save(commit=False)
            profile.user = user
            profile.save()
            messages.success(request, 'Registration successful. Please login.')
            return redirect('students:login')
    else:
        uform = UserRegistrationForm()
        pform = StudentProfileForm()
    return render(request, 'students/register.html', {'uform': uform, 'pform': pform})
