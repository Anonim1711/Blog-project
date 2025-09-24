from django.urls import path
from .views import register_view, login_view, dashboard, update_profile, create_blog, my_blogs, update_blog, delete_blog, log_out

urlpatterns = [
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('dashboard/', dashboard, name='dashboard'),
    path('update_profile/', update_profile, name='update_profile'),
    path('create_blog/', create_blog, name='create_blog'),
    path('my_blogs/', my_blogs, name = 'my_blogs'),
    path('update_blog/<int:blog_id>', update_blog, name='update_blog'),
    path('delete_blog/<int:blog_id>', delete_blog, name='delete_blog'),
    path('logout/', log_out, name='logout'),
]
