from django.core.paginator import Paginator
from django.db.models import Count, Q
from django.utils import timezone

from .models import Post

POSTS_PER_PAGE = 10


# задание №5. скрытые и отложенные записи доступны только автору
def get_posts(user=None):
    visible = Q(is_published=True, category__is_published=True,
                pub_date__lte=timezone.now())
    if user and user.is_authenticated:
        visible |= Q(author=user)
    return Post.objects.filter(visible).select_related(
        'author', 'location', 'category'
    ).order_by('-pub_date', '-pk')


# задания №3 и №7. пагинация и количество комментариев
def get_page(request, posts):
    posts = posts.annotate(comment_count=Count('comments'))
    return Paginator(posts, POSTS_PER_PAGE).get_page(request.GET.get('page'))
