from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.models import User
from .forms import ProfileForm
from .models import Profile,Follow
from django.contrib.auth.decorators import login_required
# Create your views here.
def profile(request,user_id):
    user=get_object_or_404(User,pk=user_id)
    profile=Profile.objects.get(user=user)
    is_following=False
    is_following=Follow.objects.filter(follower=request.user,following=user).exists()

    
    return render(request,'profile/profile.html',{'profile':profile,'is_following':is_following})
def edit(request):
    profile=Profile.objects.get(user=request.user)
    if request.method=='POST':
        form=ProfileForm(request.POST,request.FILES,instance=profile)
        if form.is_valid():
            pend=form.save(commit=False)
            if pend.user==request.user:
                pend.save()
                return redirect('home')
    else:
        form=ProfileForm(instance=profile)
    return render(request,'profile/edit.html',{'form':form})
@login_required
def follow(request, user_id):
    # Get the user whose profile we are visiting
    target_user = get_object_or_404(User, pk=user_id)
    current_user = request.user

    # Prevent following yourself
    if target_user == current_user:
        return redirect('profile', user_id=current_user.id)

    # Check if current_user already follows target_user
    relation = Follow.objects.filter(follower=current_user, following=target_user)

    if relation.exists():
        # Unfollow
        relation.delete()
    else:
        # Follow
        Follow.objects.create(follower=current_user, following=target_user)

    # Redirect back to the profile page we are viewing
    return redirect('profile', user_id=target_user.id)