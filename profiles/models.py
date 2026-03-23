from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Profile(models.Model):
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    username=models.CharField( max_length=50)
    first_name=models.CharField( blank=True,null=True,max_length=50)
    last_name=models.CharField(blank=True,null=True, max_length=50)
    image=models.ImageField( blank=True,null=True,upload_to='media/profile')
    address=models.CharField( blank=True,null=True,max_length=50)
    def __str__(self):
        return self.username
    
class Follow(models.Model):
    follower=models.ForeignKey(User, on_delete=models.CASCADE,related_name='following')
    following=models.ForeignKey(User,  on_delete=models.CASCADE,related_name='follower')
    created_at=models.DateTimeField(  auto_now_add=True)