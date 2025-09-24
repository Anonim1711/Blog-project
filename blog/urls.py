from django.urls import path
from .views import home, blog_detail, dis_like, add_like, comment_view, mark_favourite, history_view, add_like_comment, dis_like_comment, favourite_blogs


urlpatterns = [
    path('', home, name='home'),
    path('blog/<int:blog_id>/', blog_detail, name='blog_detail'),
    path('add_like/<int:blog_id>/', add_like, name='add_like'),
    path('dis_like/<int:blog_id>/', dis_like, name='dis_like'),
    path('comment/', comment_view, name='comment_view'),
    path('mark_favourite/<int:blog_id>/', mark_favourite, name='mark_favourite'),
    path('add_like_comment/<int:comment_id>/', add_like_comment, name='add_like_comment'),
    path('dis_like_comment/<int:comment_id>/', dis_like_comment, name='dis_like_comment'),
    path('history/', history_view, name='history_view'),
    path('favourite_blogs/', favourite_blogs, name='favourite_blogs'),
]