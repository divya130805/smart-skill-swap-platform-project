from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm, SkillForm, RateSessionForm
from .models import Skill


def home(request):
    return render(request, 'index.html')

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registration successful.")
            return redirect("dashboard")
        else:
            messages.error(request, "Unsuccessful registration. Invalid information.")
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.info(request, f"You are now logged in as {username}.")
                return redirect("dashboard")
            else:
                messages.error(request, "Invalid username or password.")
        else:
             messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

@login_required
def dashboard(request):
    return render(request, 'dashboard.html')

@login_required
def profile(request):
    return render(request, 'profile.html')

@login_required
@login_required
def manage_skills(request):
    user_skills = Skill.objects.filter(user=request.user)
    if request.method == "POST":
        form = SkillForm(request.POST)
        if form.is_valid():
            skill = form.save(commit=False)
            skill.user = request.user
            skill.save()
            messages.success(request, "Skill added successfully!")
            return redirect('manage_skills')
    else:
        form = SkillForm()
    
    return render(request, 'manage_skills.html', {'form': form, 'skills': user_skills})

@login_required
def search_skills(request):
    return render(request, 'search_skills.html')

def logout_view(request):
    logout(request)
    messages.info(request, "You have successfully logged out.")
    return redirect('home')

from django.utils import timezone
from .models import Session

@login_required
def my_sessions(request):
    teaching_sessions = Session.objects.filter(teacher=request.user).order_by('scheduled_time')
    learning_sessions = Session.objects.filter(student=request.user).order_by('scheduled_time')
    return render(request, 'my_sessions.html', {
        'teaching_sessions': teaching_sessions,
        'learning_sessions': learning_sessions
    })

@login_required
def book_session(request, skill_id):
    skill = Skill.objects.get(id=skill_id)
    if request.method == "POST":
        scheduled_time = request.POST.get('scheduled_time')
        print(f"DEBUG: Booking session. Skill: {skill.name}, User: {request.user.username}, Time: {scheduled_time}")
        
        if scheduled_time:
            try:
                session = Session.objects.create(
                    student=request.user,
                    teacher=skill.user,
                    skill=skill,
                    scheduled_time=scheduled_time,
                    status='Pending'
                )
                print(f"DEBUG: Session created: {session}")
                messages.success(request, f"Session requested with {skill.user.username} for {skill.name}!")
                return redirect('my_sessions')
            except Exception as e:
                print(f"DEBUG: Error creating session: {e}")
                messages.error(request, f"Error booking session: {e}")
        else:
            print("DEBUG: No scheduled_time provided")
            messages.error(request, "Please select a date and time.")
            
    return render(request, 'book_session.html', {'skill': skill})

@login_required
def mark_completed(request, session_id):
    session = Session.objects.get(id=session_id)
    if request.user == session.student or request.user == session.teacher:
        session.status = 'Completed'
        session.save()
        # Transfer credits (Simplified)
        student_profile = session.student.profile
        teacher_profile = session.teacher.profile
        student_profile.credits -= 1
        teacher_profile.credits += 1
        student_profile.save()
        teacher_profile.save()
        messages.success(request, "Session marked as completed. Credits transferred.")
        
        if request.user == session.student:
            return redirect('rate_teacher', session_id=session.id)
    return redirect('my_sessions')

@login_required
def rate_teacher(request, session_id):
    session = Session.objects.get(id=session_id)
    if request.user != session.student:
        return redirect('dashboard')
        
    if request.method == "POST":
        form = RateSessionForm(request.POST, instance=session)
        if form.is_valid():
            form.save()
            messages.success(request, "Feedback submitted successfully!")
            return redirect('dashboard')
    else:
        form = RateSessionForm(instance=session)
    
    return render(request, 'rate_teacher.html', {'form': form, 'session': session})

@login_required
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')

@login_required
def user_management(request):
    return render(request, 'user_management.html')
