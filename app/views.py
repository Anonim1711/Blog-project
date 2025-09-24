from django.shortcuts import render, redirect
from .forms import RegisterForm, LoginForm
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from .forms import UpdateProfileForm
from blog.forms import BlogForm
from blog.models import Blog

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            redirect("login")
        else:
            messages.add_message(request, level = messages.ERROR, message=f"{form.errors}")

    return render(request, 'register.html', {'form': RegisterForm})


def login_view(request):

    if request.method == 'POST':

        form = LoginForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user:
                login(request, user)
                return redirect('dashboard')
            else:
                messages.add_message(request, level = messages.ERROR, message='Invalid username or password.')


    return render(request, 'login.html', {'form': LoginForm()})

def update_profile(request):
    
    if not request.user.is_authenticated:
        return redirect('login')
    
    if request.method == 'POST':
        form = UpdateProfileForm(data = request.POST, instance = request.user)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
        else:
            messages.add_message(request, level = messages.ERROR, message=f"{form.errors}")

    return render(request, 'update_profile.html', {'form': UpdateProfileForm(instance=request.user)})

def dashboard(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, 'dashboard.html')


def create_blog(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    if request.method == 'POST':
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            blog = form.save(commit=False)
            blog.author = request.user
            blog.save()
            return redirect('dashboard')
        else:
            messages.add_message(request, level = messages.ERROR, message=f"{form.errors}")
    return render(request, 'create_blog.html', {'form': BlogForm})


def my_blogs(request):
    form = Blog.objects.filter(author = request.user)

    context = {
        'blogs': form,
    }
    return render(request, 'my_blogs.html', context)


def update_blog(request, blog_id):
    
    if not request.user.is_authenticated:
        return redirect('login')
    
    blog = Blog.objects.get(id=blog_id, author = request.user)
    if request.method == 'POST':
        blog_update = BlogForm(request.POST, instance=blog)
        if blog_update.is_valid():
            blog_update.save()
            return redirect('my_blogs')
        else:
            messages.add_message(request, level = messages.ERROR, message=f"{blog_update.errors}")

    return render(request, 'update_blog.html', {'form': BlogForm(instance=blog)})


def delete_blog(request, blog_id):
    if not request.user.is_authenticated:
        return redirect('login')
    
    blog = Blog.objects.get(id=blog_id, author = request.user)
    if blog.author != request.user:
        messages.add_message(request, level = messages.ERROR, message='You are not authorized to delete this blog.')
        return redirect('my_blogs')
    
    blog.delete()
    return redirect('my_blogs')


def log_out(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    logout(request)
    return redirect('login')


