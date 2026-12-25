from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EditPostForm, NewPostForm
from .models import BlogPost


def index(request):
    """Public homepage: introduce the author and list every post by date."""
    posts = BlogPost.objects.select_related('owner').all()
    return render(request, 'blogs/index.html', {'posts': posts})


def post_detail(request, post_id):
    """Public detail page: anyone can read the full text."""
    post = get_object_or_404(BlogPost, pk=post_id)
    return render(request, 'blogs/post_detail.html', {'post': post})


@login_required
def new_post(request):
    """Create a post; owner is always the signed-in user."""
    form = NewPostForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        post = form.save(commit=False)
        post.owner = request.user
        post.save()
        return redirect('blogs:index')
    return render(request, 'blogs/new_post.html', {'form': form})


@login_required
def edit_post(request, post_id):
    """Edit an existing post, only if the signed-in user is its owner."""
    post = get_object_or_404(BlogPost, pk=post_id)

    # Check ownership BEFORE processing the form (both GET and POST).
    if post.owner != request.user:
        return HttpResponseForbidden('You are not allowed to edit this post.')

    form = EditPostForm(request.POST or None, instance=post)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('blogs:index')
    return render(request, 'blogs/edit_post.html', {'form': form, 'post': post})
