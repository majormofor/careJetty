
# Create your views here.
from django.shortcuts import render, get_object_or_404
from .models import BlogPost

# List all published blog posts
def blog_list(request):
    blogs = BlogPost.objects.filter(is_published=True).order_by('-created_at')
    context = {
        'blogs': blogs
    }
    return render(request, 'blog/blog_list.html', context)


# Display a single blog post
def blog_detail(request, slug):
    blog = get_object_or_404(BlogPost, slug=slug, is_published=True)
    context = {
        'blog': blog
    }
    return render(request, 'blog/blog_detail.html', context)
