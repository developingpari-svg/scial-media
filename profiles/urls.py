from django.urls import path
from . import views
urlpatterns = [
    path("<int:user_id>/",views.profile,name='profile'),
    path("edit/",views.edit,name='edit_profile'),
    path("follow/<int:user_id>/",views.follow,name='follow'),
    
    
    
]
