from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Post(models.Model):
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    title=models.CharField( max_length=50)
    content=models.TextField()
    created_at=models.DateTimeField( auto_now_add=True)
    image=models.ImageField(upload_to='media/posts')

    def __str__(self):
        return self.title
    
class Like(models.Model):
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    post=models.ForeignKey(Post, on_delete=models.CASCADE,related_name='likes')
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.post
    
    class Meta:
        unique_together=['user','post']