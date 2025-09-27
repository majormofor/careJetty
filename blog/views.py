
# Create your views here.
from django.shortcuts import render, get_object_or_404
from .models import BlogPost, Comment
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
# List all published blog posts
def blog_list(request):
    blogs = BlogPost.objects.filter(is_published=True).order_by('-created_at')
    context = {
        'blogs': blogs
    }
    return render(request, 'blog/blog_list.html', context)


# Display a single blog post + comments
def blog_detail(request, slug):
    blog = get_object_or_404(BlogPost, slug=slug, is_published=True)
    comments = blog.comments.all()  # <- add this
    return render(request, 'blog/blog_detail.html', {'blog': blog, 'comments': comments})

# comment
def add_comment(request, slug):
    blog = get_object_or_404(BlogPost, slug=slug, is_published=True)
    if request.method == 'POST':
        name = request.POST.get('name', '').strip() or 'Anonymous'
        content = request.POST.get('content', '').strip()
        if content:
            Comment.objects.create(blog=blog, name=name, content=content)
            messages.success(request, 'Thanks for your comment!')
    return redirect('blog:detail', slug=slug)