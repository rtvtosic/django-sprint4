from django import forms

from .models import Comment, Post, User


# задание №2. редактирование профиля
class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'username', 'email')


# задания №4, №5 и №6. создание и редактирование публикации
class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ('title', 'text', 'pub_date', 'location', 'category', 'image')
        widgets = {
            'pub_date': forms.DateTimeInput(
                format='%Y-%m-%dT%H:%M:%S',
                attrs={'type': 'datetime-local', 'step': 1}
            )
        }


# задание №7. текст комментария
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)
