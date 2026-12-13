from django.urls import path

from . import views

# задание №2. регистрация
urlpatterns = [
    path('registration/', views.RegistrationView.as_view(),
         name='registration'),
]
