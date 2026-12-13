from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import CommentForm, PostForm, ProfileForm
from .models import Category, Comment, Post, User
from .utils import get_page, get_posts


# задание №3. главная страница и публикации категории
def index(request):
    context = {'page_obj': get_page(request, get_posts())}
    return render(request, 'blog/index.html', context)


def category_posts(request, category_slug):
    if not category_slug:
        return redirect('blog:index')
    category = get_object_or_404(
        Category, slug=category_slug, is_published=True
    )
    posts = get_posts().filter(category=category)
    context = {
        'category': category,
        'page_obj': get_page(request, posts)
    }
    return render(request, 'blog/category.html', context)


# задания №2, №3 и №5. профиль и публикации пользователя
def profile(request, username):
    author = get_object_or_404(User, username=username)
    posts = get_posts(request.user).filter(author=author)
    context = {
        'profile': author,
        'page_obj': get_page(request, posts)
    }
    return render(request, 'blog/profile.html', context)


# задание №2. редактирование своего профиля
@login_required
def edit_profile(request):
    form = ProfileForm(request.POST or None, instance=request.user)
    if form.is_valid():
        user = form.save()
        return redirect('blog:profile', username=user.username)
    return render(request, 'blog/user.html', {'form': form})


# задания №5 и №7. просмотр публикации и комментариев
def post_detail(request, post_id):
    post = get_object_or_404(get_posts(request.user), pk=post_id)
    return render_post(request, post, CommentForm())


def render_post(request, post, form):
    context = {
        'post': post,
        'form': form,
        'comments': post.comments.select_related('author')
    }
    return render(request, 'blog/detail.html', context)


# задания №4 и №5. добавление публикации с изображением
@login_required
def create_post(request):
    form = PostForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.instance.author = request.user
        form.save()
        return redirect('blog:profile', username=request.user.username)
    return render(request, 'blog/create.html', {'form': form})


# задание №6. редактирование своей публикации
@login_required
def edit_post(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    if post.author_id != request.user.pk:
        return redirect('blog:post_detail', post_id=post_id)
    form = PostForm(request.POST or None, request.FILES or None, instance=post)
    if form.is_valid():
        form.save()
        return redirect('blog:post_detail', post_id=post_id)
    return render(request, 'blog/create.html', {'form': form})


# задание №7. добавление и редактирование комментариев
@login_required
@require_POST
def add_comment(request, post_id):
    post = get_object_or_404(get_posts(request.user), pk=post_id)
    form = CommentForm(request.POST)
    if form.is_valid():
        form.instance.post = post
        form.instance.author = request.user
        form.save()
        return redirect('blog:post_detail', post_id=post_id)
    return render_post(request, post, form)


@login_required
def edit_comment(request, post_id, comment_id):
    comment = get_object_or_404(
        Comment, pk=comment_id, post_id=post_id, author=request.user
    )
    form = CommentForm(request.POST or None, instance=comment)
    if form.is_valid():
        form.save()
        return redirect('blog:post_detail', post_id=post_id)
    context = {'comment': comment, 'form': form}
    return render(request, 'blog/comment.html', context)


# задание №8. подтверждение и удаление своих материалов
@login_required
def delete_post(request, post_id):
    post = get_object_or_404(Post, pk=post_id, author=request.user)
    if request.method == 'POST':
        post.delete()
        return redirect('blog:profile', username=request.user.username)
    context = {'form': PostForm(instance=post)}
    return render(request, 'blog/create.html', context)


@login_required
def delete_comment(request, post_id, comment_id):
    comment = get_object_or_404(
        Comment, pk=comment_id, post_id=post_id, author=request.user
    )
    if request.method == 'POST':
        comment.delete()
        return redirect('blog:post_detail', post_id=post_id)
    return render(request, 'blog/comment.html', {'comment': comment})
