from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Blog(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    title= models.CharField(max_length=200)
    text = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    # image = models.ImageField(upload_to='Blog_images/')
    # video = models.URLField()
    # video_src = models.FileField(upload_to='Blog_video/')
    like = models.IntegerField(default=0)
    dislike = models.IntegerField(default=0)
    seen = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)


    @property
    def add_seen(self):
        self.seen += 1
        self.save()

    def add_like(self):
        self.like += 1
        self.save()

    def rem_like(self):
        self.like -= 1
        self.save()

    def add_dislike(self):
        self.dislike += 1
        self.save()

    def rem_dislike(self):
        self.dislike -= 1
        self.save()


    def __str__(self):
        return self.title
    
class Favourite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.user.username} marked {self.blog.title} as favourite'

class Comment(models.Model):
    reply = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE, related_name='replies')
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE, blank=True)
    text = models.TextField()
    like = models.IntegerField(default=0, blank=True)
    dislike = models.IntegerField(default=0, blank=True)

    def add_like(self):
        self.like += 1
        self.save()

    def rem_like(self):
        self.like -= 1
        self.save()

    def add_dislike(self):
        self.dislike += 1
        self.save()

    def rem_dislike(self):
        self.dislike -= 1
        self.save()

    def __str__(self):
        return f'Comment by {self.user.username} on {self.blog.title}'

class History(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE)
    seen_time = models.DateTimeField(blank = True, null=True, auto_now=True)

    class Meta:
        ordering = ['-seen_time']


    def __str__(self):
        return f'History of {self.user.username} for {self.blog.title}'
    

