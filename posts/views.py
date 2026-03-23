from django.shortcuts import render,redirect,get_object_or_404
from .forms import PostForm
from .models import Post,Like
from profiles.models import Follow
from django.contrib.auth.decorators import login_required
# Create your views here.
@login_required
def home(request):
    posts=Post.objects.all()
    for post in posts:
        post.liked=post.likes.filter(user=request.user).exists()
    return render(request,'home.html',{'posts':posts})
def create_post(request):
    if request.method=='POST':
        form=PostForm(request.POST,request.FILES)
        if form.is_valid():
            pend=form.save(commit=False)
            pend.user=request.user
            pend.save()
            return redirect('home')
    else:
        form=PostForm()
    return render(request,'posts/create.html',{'form':form})
def edit_post(request,pk):
    post=get_object_or_404(Post,pk=pk)
    if request.method=='POST':
        form=PostForm(request.POST,request.FILES,instance=post)
        if form.is_valid():
            pend=form.save(commit=False)
            if pend.user==request.user:
                pend.save()
                return render('edit_post', pk)
    else:
        form=PostForm(instance=post)
    return render(request,'posts/create.html',{'form':form})
def delete_post(request,pk):
    post=get_object_or_404(Post,pk=pk)
    if request.method=='POST':
        post.delete()
        return ('home')
    return render(request,'posts/delete.html',{'post':post})
def like_post(request,pk):
    user=request.user
    post=get_object_or_404(Post,pk=pk)
    liked=post.likes.filter(user=user).exists()
    if liked:
        post.likes.filter(user=user).delete()
    else:
        Like.objects.create(user=user,post=post)
    return redirect('home')
def follow(request,user_id):
    target_user=get_object_or_404(User,pk=user_id)
    current_user=request.user
    is_follow=Follow.objects.filter(follower=current_user,following=target_user).exists()
    if is_follow:
        Follow.objects.filter(follower=current_user,following=target_user).delete()
    else:
        Follow.objects.create(follower=current_user,following=target_user)
    return redirect('profile', user_id=user_id)            