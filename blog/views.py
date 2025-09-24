from django.shortcuts import render, redirect
from .models import Blog, Comment, History, Favourite
from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from .forms import CommentForm
from django.contrib import messages

def home(request):
    if  request.user.is_authenticated:
        user_history = History.objects.filter(user=request.user).values_list('blog__category__name', flat=True)[:10]
        print(user_history)
        
        if user_history:
            blogs = Blog.objects.filter(category__name__in=user_history).order_by('-created_at')
            extended = Blog.objects.exclude(category__name__in=user_history).order_by('-created_at')
            context = {
            'blogs':blogs,
            'extended': extended,
            }
            return render(request, 'home.html', context)


    blogs = Blog.objects.all().order_by('-seen')

    context = {
        'blogs':blogs
    }

    return render(request, 'home.html', context)

def blog_detail(request, blog_id):
    blog = get_object_or_404(Blog, id=blog_id)

    if request.user.is_authenticated:
        history, created = History.objects.get_or_create(user = request.user, blog = blog)
        if not created:
            history.save()

    seen = request.session.get(f'seen_blog_{blog.id}', False)

    if not seen:
        blog.add_seen
        request.session[f'seen_blog_{blog.id}'] = True

    comments = Comment.objects.filter(blog = blog, reply__isnull = True)
    replies = Comment.objects.filter(blog = blog, reply__isnull = False)

    return render(request, 'blog_details.html', {'blog': blog, 'comments': comments, 'replies': replies})


def add_like(request, blog_id):
    blog = get_object_or_404(Blog, id=blog_id)
    
    liked = request.session.get(f'like_blog_{blog.id}', False)
    disliked = request.session.get(f'dislike_blog_{blog.id}', False)

    if not liked:
        blog.add_like()
        request.session[f'like_blog_{blog.id}'] = True
        if disliked:
            blog.rem_dislike()
            request.session[f'dislike_blog_{blog.id}'] = False
    elif liked:
        blog.rem_like()
        request.session[f'like_blog_{blog.id}'] = False
    
    return JsonResponse({'like':blog.like, 'dislike':blog.dislike})


def dis_like(request, blog_id):
    blog = get_object_or_404(Blog, id=blog_id)
    
    liked = request.session.get(f'like_blog_{blog.id}', False)
    disliked = request.session.get(f'dislike_blog_{blog.id}', False)

    if not disliked:
        blog.add_dislike()
        request.session[f'dislike_blog_{blog.id}'] = True
        if liked:
            blog.rem_like()
            request.session[f'like_blog_{blog.id}'] = False
    elif disliked:
        blog.rem_dislike()
        request.session[f'dislike_blog_{blog.id}'] = False

    return JsonResponse({'like':blog.like, 'dislike':blog.dislike})


def comment_view(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.save()
        else:
            messages.add_message(request, messages.ERROR, form.errors)
    
    return redirect(request.META.get('HTTP_REFERER'))


def mark_favourite(request, blog_id):
    if not request.user.is_authenticated:
        return redirect('login')
    
    favourite_blogs = Blog.objects.filter(id = blog_id) 

    context = {
        'favourite':False
    }
    if not Favourite.objects.filter(user=request.user, blog=favourite_blogs[0]).exists():
        Favourite.objects.create(user=request.user, blog=favourite_blogs[0])
        context['favourite'] = True
    elif Favourite.objects.filter(user=request.user, blog=favourite_blogs[0]).exists():
        Favourite.objects.filter(user=request.user, blog=favourite_blogs[0]).delete()
        context['favourite'] = True
        
    return JsonResponse(context)


def history_view(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    history = History.objects.filter(user=request.user)
    return render(request, 'user_history.html', {'history': history})

def add_like_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    
    liked = request.session.get(f'like_blog_{comment.id}', False)
    disliked = request.session.get(f'dislike_blog_{comment.id}', False)

    if not liked:
        comment.add_like()
        request.session[f'like_blog_{comment.id}'] = True
        if disliked:
            comment.rem_dislike()
            request.session[f'dislike_blog_{comment.id}'] = False
    elif liked:
        comment.rem_like()
        request.session[f'like_blog_{comment.id}'] = False
    
    return JsonResponse({'like_comment':comment.like, 'dislike_comment':comment.dislike})


def dis_like_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    
    liked = request.session.get(f'like_blog_{comment.id}', False)
    disliked = request.session.get(f'dislike_blog_{comment.id}', False)

    if not disliked:
        comment.add_dislike()
        request.session[f'dislike_blog_{comment.id}'] = True
        if liked:
            comment.rem_like()
            request.session[f'like_blog_{comment.id}'] = False
    elif disliked:
        comment.rem_dislike()
        request.session[f'dislike_blog_{comment.id}'] = False

    return JsonResponse({'like_comment':comment.like, 'dislike_comment':comment.dislike})



def favourite_blogs(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    favourites = Favourite.objects.filter(user=request.user)
    
    return render(request, 'favourite_blogs.html', {'favourites': favourites})