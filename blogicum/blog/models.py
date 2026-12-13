"""Модели приложения blog"""

from django.db import models
from django.contrib.auth import get_user_model


User = get_user_model()


class Location(models.Model):
    name = models.CharField(max_length=256,
                            verbose_name='Название места')

    is_published = models.BooleanField(verbose_name='Опубликовано',
                                       default=True)
    created_at = models.DateTimeField(verbose_name='Добавлено',
                                      auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'местоположение'
        verbose_name_plural = 'Местоположения'


class Category(models.Model):
    title = models.CharField(max_length=256, verbose_name='Заголовок')
    description = models.TextField(verbose_name='Описание')
    slug = models.SlugField(
        verbose_name='Идентификатор',
        help_text='Идентификатор страницы для URL;'
                  ' разрешены символы латиницы, цифры,'
                  ' дефис и подчёркивание.',
        unique=True
    )

    is_published = models.BooleanField(
        verbose_name='Опубликовано',
        default=True,
        help_text='Снимите галочку, чтобы скрыть публикацию.'
    )

    created_at = models.DateTimeField(verbose_name='Добавлено',
                                      auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'категория'
        verbose_name_plural = 'Категории'


# у одного поста один автор
# у одного автора может быть много постов (1:N)
class Post(models.Model):
    title = models.CharField(
        max_length=256,
        verbose_name='Заголовок'
    )

    text = models.TextField(
        verbose_name='Текст'
    )

    # задание №4. необязательное изображение публикации
    image = models.ImageField(
        'Изображение', upload_to='posts/', blank=True
    )

    pub_date = models.DateTimeField(
        verbose_name='Дата и время публикации',
        help_text='Если установить дату и время в'
                  ' будущем — можно делать отложенные'
                  ' публикации.'
    )

    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='Автор публикации'
    )

    location = models.ForeignKey(
        Location,
        on_delete=models.SET_NULL,
        verbose_name='Местоположение',
        null=True,
    )  # связь с Location FK

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        verbose_name='Категория',
        null=True,
    )

    is_published = models.BooleanField(
        verbose_name='Опубликовано',
        default=True
    )

    created_at = models.DateTimeField(
        verbose_name='Добавлено',
        auto_now_add=True
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'публикация'
        verbose_name_plural = 'Публикации'


# задание №7. комментарии к публикациям
class Comment(models.Model):
    post = models.ForeignKey(
        Post, on_delete=models.CASCADE, related_name='comments',
        verbose_name='Публикация'
    )
    author = models.ForeignKey(
        User, on_delete=models.CASCADE, verbose_name='Автор'
    )
    text = models.TextField(verbose_name='Комментарий')
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name='Добавлено'
    )

    def __str__(self):
        return self.text[:30]

    class Meta:
        ordering = ('created_at', 'pk')
        verbose_name = 'комментарий'
        verbose_name_plural = 'Комментарии'
