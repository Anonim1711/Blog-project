from django.contrib import admin
from .models import Blog, Comment, Favourite, History

admin.site.register(Favourite)
admin.site.register(History)
admin.site.register(Blog)
