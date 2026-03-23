from django.urls import path
from . import views
urlpatterns = [
    path('',views.home,name='home'),
    path("create_post/", views.create_post, name="create_post"),
    path("delete_post/<int:pk>/", views.delete_post, name="delete_post"),
    path("edit_post/<int:pk>/", views.edit_post, name="edit_post"),
    path("like/<int:pk>/",views.like_post,name='like_post'),
    path("follow/<int:user_id>/",views.follow,name='follow'),
]
