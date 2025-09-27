from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.blog_list, name='list'),           # List of all blog posts
    path('<slug:slug>/', views.blog_detail, name='detail'),  # Single blog post
    path('<slug:slug>/comment/', views.add_comment, name='add_comment'),

]
