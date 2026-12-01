from django.shortcuts import get_object_or_404, redirect, render

from .forms import PostForm
from .models import Post


def home(request):
	posts = Post.objects.all()
	featured_post = posts.filter(featured=True).first()
	latest_posts = posts.exclude(pk=featured_post.pk) if featured_post else posts
	return render(request, 'blog1/home.html', {
		'featured_post': featured_post,
		'latest_posts': latest_posts,
	})


def post_detail(request, slug):
	post = get_object_or_404(Post, slug=slug)
	return render(request, 'blog1/detail.html', {'post': post})


def create_post(request):
	if request.method == 'POST':
		form = PostForm(request.POST, request.FILES)
		if form.is_valid():
			post = form.save()
			return redirect('post-detail', slug=post.slug)
	else:
		form = PostForm()
	return render(request, 'blog1/post_form.html', {'form': form})
